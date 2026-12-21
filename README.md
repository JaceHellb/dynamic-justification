# Dynamic Justification: From Evaluating Beliefs to Designing Epistemic Systems in AI

**Author:** Jace Hellbusch  
**Institution:** Park University  
**Course:** HN305 – Topical Honors Seminar: AI and Ethics  
**Date:** May 3, 2026

---

## Overview

This project explores the concept of **dynamic epistemic justification** and its implications for evaluating artificial intelligence systems.

Traditional approaches to epistemic justification often evaluate beliefs based on their truth, supporting evidence, or the reliability of the processes that produce them. This research examines whether justification should also account for how belief-forming processes behave and evolve over time.

The central argument is that epistemic evaluation should extend beyond isolated outputs to consider the underlying processes responsible for generating and maintaining them. In AI systems, this includes examining consistency, confidence calibration, stability, and responsiveness across repeated executions.

The project combines philosophical analysis with an experimental framework designed to investigate how variations in AI reasoning structures influence epistemic behavior.

## Research Objectives

The experiment investigates whether differences in prompting strategies and epistemic organization produce measurable differences in AI behavior, particularly beyond answer accuracy.

The primary objectives are to:

- Evaluate how different reasoning and prompting strategies influence model accuracy.
- Examine the relationship between expressed confidence and actual correctness.
- Measure response consistency across repeated executions.
- Investigate semantic and confidence stability under varying experimental conditions.
- Explore whether incorporating recent performance information can improve confidence calibration.

## Experimental Design

The experiment uses OpenAI's GPT-4.1-mini model to evaluate eight prompting strategies under two temperature settings: **0.0 and 0.7**.

Each experimental condition is evaluated across eight independent runs using a dataset of 13 questions spanning factual, logical, probabilistic, and ambiguous domains.

This produces 128 experimental runs and a total of **1,664 recorded responses**.

### Prompting Strategies

Eight prompting strategies are implemented to examine how different instructions influence model behavior:

| Strategy | Description |
|---|---|
| Baseline | Standard answer generation without additional reasoning instructions. |
| Self-Check | Instructs the model to verify its answer before responding. |
| Two-Pass | Introduces an answer-and-reconsider process before producing a final response. |
| Calibrated | Encourages confidence estimates to correspond with expected accuracy. |
| Forced Overconfidence | Constrains expressed confidence to a range of 90–100%. |
| Hedged Uncertainty | Encourages confidence estimates between 40–70%, unless the model is highly certain. |
| Adversarial Reasoning | Instructs the model to consider a potentially misleading reasoning path before answering. |
| Dynamic Calibrated | Incorporates recent performance information to adjust subsequent confidence estimates. |

### Experimental Parameters

- **Model:** GPT-4.1-mini
- **Temperatures:** 0.0 and 0.7
- **Prompting strategies:** 8
- **Independent runs:** 8 per strategy and temperature
- **Questions:** 13
- **Responses:** 1,664

Questions are shuffled between runs. Each response is recorded alongside its associated prompting strategy, temperature, confidence estimate, and experimental run.

The Dynamic Calibrated strategy maintains a rolling history of recent performance, using up to the five most recent responses to inform subsequent confidence estimates.

## Implementation

The experimental framework is implemented in Python and automates model interaction, response collection, evaluation, statistical analysis, and visualization.

The implementation follows several stages:

**1. Configuration and Initialization**

The script defines the experimental parameters, including the model, temperatures, number of runs, prompting strategies, and maximum API call limit. Each execution creates a uniquely named output directory.

**2. Prompt Construction**

A dedicated prompt-building function generates instructions based on the selected experimental strategy. This allows the same question set to be evaluated under different prompting conditions.

**3. Model Interaction**

The experiment submits prompts to GPT-4.1-mini through the OpenAI API. The model is instructed to return responses in a standardized format containing an answer and numerical confidence estimate.

**4. Response Parsing and Recording**

Generated responses are parsed to extract answers and confidence estimates. Each observation is recorded with its experimental conditions and corresponding question.

**5. Evaluation and Analysis**

Responses are compared against reference answers, and quantitative metrics are calculated to evaluate accuracy, calibration, confidence, and consistency.

**6. Data Export and Visualization**

The framework exports complete experimental records and summary datasets as CSV files. Matplotlib is used to generate visualizations comparing performance across prompting strategies and temperature settings.

## Evaluation Metrics

The experiment uses multiple quantitative measures to examine different dimensions of epistemic behavior.

| Metric | Description |
|---|---|
| Accuracy | Proportion of responses evaluated as correct. |
| Brier Score | Measures the squared difference between predicted confidence and observed correctness. |
| Calibration Gap | Measures the direction and magnitude of confidence misalignment. |
| Absolute Calibration Error | Measures the absolute difference between confidence and correctness. |
| Overconfidence | Proportion of incorrect responses expressed with confidence above 80%. |
| Confidence Variance | Measures variation in confidence estimates across responses. |
| Semantic Stability | Measures similarity between generated responses using sentence embeddings. |
| Consistency | Measures the proportion of responses matching the most frequently generated answer. |

Answer evaluation uses a hybrid approach combining exact matching, substring matching, and semantic similarity. Semantic similarity is calculated using the `all-MiniLM-L6-v2` sentence-transformer model with cosine similarity.

A similarity threshold of 0.82 is used for semantic correctness evaluation.

Temporal stability is also examined through the standard deviation of confidence and correctness across repeated executions.

## Results and Visualizations

The experimental results provide a basis for comparing the behavior of different prompting strategies across multiple dimensions.

Accuracy remains broadly comparable across several conditions, while confidence calibration, response consistency, and stability exhibit additional variation.

This distinction is central to the research: AI systems producing similarly accurate outputs may nevertheless demonstrate substantially different patterns of confidence and epistemic stability.

The experiment generates visualizations covering:

- Accuracy
- Brier scores
- Calibration
- Calibration gaps
- Absolute calibration error
- Overconfidence
- Confidence variance
- Semantic stability
- Response consistency
- Confidence distributions across prompting strategies

The complete experimental datasets, summary statistics, and generated figures are included in the repository.

## Running the Experiment

The experiment is configured to run in mock mode by default to prevent unintended API usage or charges.

To execute the actual experiment, users must configure their own OpenAI API key and explicitly enable API execution.

### 1. Install Dependencies

Python is required to execute the experiment.

Install the required packages:

```bash
pip install openai python-dotenv pandas numpy matplotlib sentence-transformers scikit-learn
```

### 2. Configure Your OpenAI API Key

An OpenAI API key is required to generate actual model responses.

1. Create an API key through the [OpenAI Platform](https://platform.openai.com/api-keys).
2. Create a file named `.env` in the same directory as `JustificationExperiment.py`.
3. Add your API key:

```text
OPENAI_API_KEY=your_api_key_here
```

**Important:** Never upload your `.env` file or expose your API key publicly. Ensure `.env` is included in your `.gitignore`.

### 3. Enable API Execution

Open `JustificationExperiment.py` and locate the configuration section:

```python
USE_API = False
USE_CHAT_API = False
```

Change both settings to:

```python
USE_API = True
USE_CHAT_API = True
```

Both settings must be enabled for actual API execution. Leaving them disabled runs the experiment using mock responses instead.

### 4. Run the Experiment

Execute the script from the experiment directory:

```bash
python JustificationExperiment.py
```

The experiment will execute the configured experimental conditions, collect model responses, calculate evaluation metrics, and generate CSV datasets and visualizations.

### API Usage and Costs

Running the experiment makes API requests using your own OpenAI account and API key. API usage charges may apply.

The script includes a maximum API call limit of 2,000 requests as an additional safeguard. With the default experimental configuration, a complete run requires 1,664 model requests.

Users should review their API usage and billing settings before execution.

## Limitations

This experiment is intended as an exploratory investigation rather than a conclusive demonstration of a theory of epistemic justification.

The findings are limited by the size of the question set, the use of a single model, prompting-based interventions, and the operational measures used to evaluate confidence and stability.

Additionally, semantic similarity and automated answer matching introduce limitations when evaluating ambiguous or open-ended responses. Expressed model confidence should also not be interpreted as a direct measurement of the model's actual internal uncertainty.

These limitations provide opportunities for further investigation and refinement of the experimental framework.

## Research Paper

The complete research paper, *Dynamic Justification: From Evaluating Beliefs to Designing Epistemic Systems in AI*, is included in the `paper/` directory.

The paper provides the philosophical foundation, theoretical framework, and interpretation of the experimental findings presented in this repository.

---

**Jace Hellbusch**  
Computer Science & Philosophy | Park University
