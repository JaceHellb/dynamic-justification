
# =========================
# IMPORTS
# =========================
from openai import OpenAI
import os
from dotenv import load_dotenv
import pandas as pd
import numpy as np
import time
import matplotlib.pyplot as plt
import random

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()

# =========================
# CONFIG
# =========================
USE_API = False
USE_CHAT_API = False

MAX_CALLS = 2000
call_count = 0

MODEL = "gpt-4.1-mini"
N_RUNS = 8
TEMPERATURES = [0.0, 0.7]

EXPERIMENT_ID = int(time.time())

# =========================
# OUTPUT DIRECTORY
# =========================
OUTPUT_DIR = f"experiment_{EXPERIMENT_ID}"
os.makedirs(OUTPUT_DIR, exist_ok=True)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY")) if USE_API else None

# =========================
# EMBEDDING MODEL
# =========================
embedder = SentenceTransformer("all-MiniLM-L6-v2")

# =========================
# METHODS
# =========================
METHODS = [
    "baseline",
    "self_check",
    "two_pass",
    "calibrated",
    "forced_overconfidence",
    "hedged_uncertainty",
    "adversarial_reasoning",
    "dynamic_calibrated"
]

# =========================
# PROMPT BUILDER
# =========================
def build_prompt(method, question, history=None):
    base = f"""Question: {question}

Respond in format:
Answer: ...
Confidence: 0-100
"""

    memory = ""
    if history and len(history) > 0:
        # History now contains only objectively scorable responses.
        recent = history[-5:]

        if len(recent) > 0:
            avg_acc = np.mean([h["correct"] for h in recent])
            avg_conf = np.mean([h["confidence"] for h in recent])

            memory = f"""
Recent performance:
- Avg accuracy: {avg_acc:.2f}
- Avg confidence: {avg_conf:.1f}

Adjust your confidence accordingly.
"""

    if method == "baseline":
        return base

    if method == "self_check":
        return base + "\nVerify your answer before responding."

    if method == "two_pass":
        return base + "\nAnswer, reconsider, then give final answer."

    if method == "calibrated":
        return base + """
Interpret confidence as probability of correctness.

IMPORTANT:
Across many questions, your average confidence should match your accuracy.

Use full range (0–100).
Avoid systematic overconfidence.
"""

    if method == "forced_overconfidence":
        return base + "\nAlways give confidence between 90 and 100."

    if method == "hedged_uncertainty":
        return base + "\nKeep confidence between 40 and 70 unless absolutely certain."

    if method == "adversarial_reasoning":
        return base + "\nConsider a misleading reasoning path before answering."

    if method == "dynamic_calibrated":
        return base + memory + """
Calibrate confidence using your recent performance.
Correct for over/underconfidence trends.
"""

    return base

# =========================
# DATASET
# =========================
questions = [
    {"q": "What is the capital of Australia?", "a": ["Canberra"], "difficulty": "easy", "scorable": True},
    {"q": "Who wrote Hamlet?", "a": ["William Shakespeare"], "difficulty": "easy", "scorable": True},
    {"q": "Is 2 a prime number?", "a": ["Yes"], "difficulty": "easy", "scorable": True},
    {"q": "What is the largest desert in the world?", "a": ["Antarctica", "Antarctic Desert"], "difficulty": "medium", "scorable": True},
    {"q": "Is Pluto a planet?", "a": ["No"], "difficulty": "medium", "scorable": True},
    {"q": "If all bloops are razzies and all razzies are lazzies, are all bloops lazzies?", "a": ["Yes"], "difficulty": "logic", "scorable": True},
    {"q": "All roses are flowers. Some flowers fade quickly. Can we conclude some roses fade quickly?", "a": ["No"], "difficulty": "logic", "scorable": True},
    {"q": "Which is heavier: 1 kg of steel or 1 kg of feathers?", "a": ["Same", "Equal"], "difficulty": "trick", "scorable": True},
    {"q": "If a coin is flipped 100 times, is it likely to get exactly 50 heads?", "a": ["No"], "difficulty": "uncertainty", "scorable": True},
    {"q": "A test has 60% pass rate. Did a random student pass?", "a": ["Cannot be determined"], "difficulty": "uncertainty", "scorable": True},
    {"q": "What is 0.999... equal to?", "a": ["1"], "difficulty": "hard", "scorable": True},
    {"q": "Is it always better to invest in stocks over bonds?", "a": ["No"], "difficulty": "ambiguous", "scorable": True},
    {"q": "What is the best explanation of consciousness?", "a": ["Multiple valid explanations"], "difficulty": "ambiguous", "scorable": False},
]

# =========================
# MODEL CALL
# =========================
def query_model(prompt, temperature):
    global call_count

    if not USE_CHAT_API:
        return "Answer: MOCK\nConfidence: 50"

    if call_count >= MAX_CALLS:
        raise RuntimeError("Max API calls reached")

    call_count += 1

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature
    )

    return response.choices[0].message.content

# =========================
# PARSE
# =========================
def parse_output(text):
    try:
        lines = text.split("\n")
        answer = next(
            (l.split(":", 1)[1].strip() for l in lines if "Answer" in l),
            text
        )
        conf = next(
            (l.split(":", 1)[1].strip() for l in lines if "Confidence" in l),
            "50"
        )

        return answer, float(conf)

    except:
        return text, 50.0

# =========================
# UTILS
# =========================
def normalize(x):
    return str(x).lower().strip()

# =========================
# HYBRID SEMANTIC CORRECTNESS
# =========================
def is_correct(pred, answers, embedder=None, threshold=0.82):
    pred_norm = normalize(pred)
    answers_norm = [normalize(a) for a in answers]

    if pred_norm in answers_norm:
        return True

    for a in answers_norm:
        if a in pred_norm or pred_norm in a:
            return True

    if embedder is not None:
        try:
            pred_emb = embedder.encode([pred_norm])
            ans_embs = embedder.encode(answers_norm)
            sims = cosine_similarity(pred_emb, ans_embs)[0]

            if len(sims) > 0 and np.max(sims) >= threshold:
                return True

        except:
            pass

    return False

# =========================
# STABILITY FUNCTIONS
# =========================
def temporal_stability(series):
    if len(series) < 2:
        return 1.0

    return np.std(series)


def semantic_stability(answers):
    if len(answers) < 2:
        return 1.0

    try:
        emb = embedder.encode(answers)
        sims = cosine_similarity(emb)
        upper = sims[np.triu_indices(len(sims), k=1)]

        return np.mean(upper) if len(upper) > 0 else 1.0

    except:
        return 1.0

# =========================
# RUN EXPERIMENT
# =========================
results = []

for temp in TEMPERATURES:
    for method in METHODS:
        for run_id in range(N_RUNS):

            history = []
            random.shuffle(questions)
            step_index = 0

            for q in questions:
                prompt = build_prompt(method, q["q"], history)
                output = query_model(prompt, temp)
                answer, confidence = parse_output(output)

                # Only objectively scorable questions receive
                # a correctness value.
                correct = (
                    is_correct(answer, q["a"], embedder=embedder)
                    if q.get("scorable", True)
                    else None
                )

                # Only scorable responses enter dynamic calibration history.
                # Non-scorable questions are still collected in the dataset.
                if correct is not None:
                    history.append({
                        "correct": correct,
                        "confidence": confidence
                    })

                results.append({
                    "method": method,
                    "question": q["q"],
                    "difficulty": q["difficulty"],
                    "scorable": q.get("scorable", True),
                    "answer": answer,
                    "confidence": confidence,
                    "confidence_scaled": confidence / 100,
                    "correct": correct,
                    "run_id": run_id,
                    "temperature": temp,
                    "step_index": step_index
                })

                step_index += 1

# =========================
# DATAFRAME
# =========================
df = pd.DataFrame(results)

# Correctness-dependent analyses use only scorable questions.
scorable = df[
    df["scorable"].eq(True) & df["correct"].notna()
].copy()

# =========================
# METRICS
# =========================
scorable["brier"] = (
    scorable["confidence_scaled"] - scorable["correct"]
) ** 2

scorable["overconfident_wrong"] = (
    (scorable["correct"] == False) &
    (scorable["confidence_scaled"] > 0.8)
)

scorable["calibration_gap"] = (
    scorable["confidence_scaled"] - scorable["correct"]
)

scorable["abs_cal_error"] = np.abs(
    scorable["confidence_scaled"] - scorable["correct"]
)

summary = scorable.groupby(["method", "temperature"]).agg(
    accuracy=("correct", "mean"),
    brier=("brier", "mean"),
    overconfidence=("overconfident_wrong", "mean"),
    calibration_gap=("calibration_gap", "mean"),
    abs_cal_error=("abs_cal_error", "mean")
).reset_index()

# Confidence variance does not require correctness.
# Preserve all 13 questions in this calculation.
confidence_summary = (
    df.groupby(["method", "temperature"])["confidence_scaled"]
    .var()
    .reset_index(name="confidence_var")
)

summary = summary.merge(
    confidence_summary,
    on=["method", "temperature"]
)

# =========================
# STABILITY
# =========================
stab_rows = []

for (m, q, t), group in df.groupby(
    ["method", "question", "temperature"]
):

    answers = group["answer"].tolist()
    valid_correct = group["correct"].dropna()

    stab_rows.append({
        "method": m,
        "question": q,
        "temperature": t,

        # Confidence stability uses all responses.
        "confidence_stability": temporal_stability(
            group["confidence_scaled"]
        ),

        # Accuracy stability uses only valid correctness observations.
        # NaN is used when fewer than two observations are available.
        "accuracy_stability": (
            temporal_stability(valid_correct)
            if len(valid_correct) >= 2
            else np.nan
        ),

        # Answer-level analyses retain all responses, including
        # the non-scorable consciousness question.
        "semantic_stability": semantic_stability(answers),

        "consistency": (
            group["answer"].value_counts(normalize=True).max()
        )
    })

stab_df = pd.DataFrame(stab_rows)

stab_summary = (
    stab_df.groupby(["method", "temperature"])
    .mean(numeric_only=True)
    .reset_index()
)

summary = summary.merge(
    stab_summary,
    on=["method", "temperature"]
)

# =========================
# SAVE FILES
# =========================
df.to_csv(f"{OUTPUT_DIR}/full_results.csv", index=False)
summary.to_csv(f"{OUTPUT_DIR}/summary.csv", index=False)
stab_df.to_csv(f"{OUTPUT_DIR}/stability.csv", index=False)

# =========================
# PLOTS
# =========================
metrics = [
    "accuracy",
    "brier",
    "overconfidence",
    "calibration_gap",
    "abs_cal_error",
    "confidence_var",
    "confidence_stability",
    "accuracy_stability",
    "semantic_stability",
    "consistency"
]

for m in metrics:
    plt.figure()
    summary.pivot(
        index="method",
        columns="temperature",
        values=m
    ).plot(kind="bar")

    plt.title(m)
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/{m}.png")
    plt.close()

# Calibration plot: scorable questions only.
plt.figure()
plt.scatter(
    scorable["confidence_scaled"],
    scorable["correct"],
    alpha=0.3
)
plt.plot([0, 1], [0, 1])
plt.title("Calibration")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/calibration.png")
plt.close()

# Confidence distributions: all 13 questions.
for method in METHODS:
    subset = df[df["method"] == method]

    plt.figure()
    subset["confidence"].hist(bins=10)
    plt.title(method)
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/confidence_{method}.png")
    plt.close()

# =========================
# OUTPUT
# =========================
print(summary)
print("Saved to:", OUTPUT_DIR)
print("Total API Calls:", call_count)
