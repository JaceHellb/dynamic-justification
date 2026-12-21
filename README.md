# Dynamic Justification: From Evaluating Beliefs to Designing Epistemic Systems in AI

**Author:** Jace Hellbusch  
**Institution:** Park University  
**Course:** HN305 – Topical Honors Seminar: AI and Ethics  
**Date:** May 3, 2026

---

## Overview

This project investigates how artificial intelligence systems evaluate, express, and maintain confidence in their responses. It explores the idea of *dynamic justification*: evaluating not only whether an individual answer is correct, but also the processes through which an AI system generates and maintains its beliefs.

The experiment examines how different prompting strategies influence model accuracy, confidence calibration, response consistency, and semantic stability. By comparing these behaviors across repeated executions and temperature settings, the project explores how epistemic evaluation can extend beyond individual outputs toward the design of more reliable AI systems.

The experiment was developed in Python and uses OpenAI's GPT-4.1-mini model when API mode is enabled.

## Research Objectives

The experiment was designed to investigate several questions:

- How do different prompting strategies influence model accuracy and confidence?
- Does increased reasoning or self-evaluation improve confidence calibration?
- How consistent are responses across repeated executions?
- How does temperature influence response stability and confidence?
- Can performance from previous responses be used to dynamically adjust subsequent confidence?

The broader objective is to explore how AI systems can be evaluated not only by the correctness of their outputs, but also by the reliability of the processes behind those outputs.

## Experimental Design

The experiment compares eight prompting strategies across two temperature settings: **0.0 and 0.7**.

Each strategy-temperature combination is executed eight independent times, with 13 questions included in each run.

This produces:

- 8 prompting strategies
- 2 temperature settings
- 8 independent runs per condition
- 13 questions per run
- **1,664 total responses**

### Prompting Strategies

The experiment uses eight strategies to examine different approaches to generating and evaluating responses:

1. **Baseline:** Generates a response without additional reasoning or confidence-calibration instructions.
2. **Self-Check:** Encourages the model to review its response before providing a final answer.
3. **Two-Pass:** Uses a two-stage process in which the model first generates an answer and then evaluates or revises it.
4. **Calibrated:** Encourages the model to express confidence in proportion to its perceived certainty.
5. **Forced Overconfidence:** Encourages the model to express unusually high confidence, allowing the effects of overconfidence to be examined.
6. **Hedged Uncertainty:** Encourages the model to acknowledge uncertainty and avoid overstating its confidence.
7. **Adversarial Reasoning:** Encourages the model to challenge or scrutinize its initial response before finalizing an answer.
8. **Dynamic Calibrated:** Uses recent performance history to adjust subsequent confidence estimates. The strategy considers up to five recent responses when making these adjustments.

### Experimental Parameters

| Parameter | Setting |
|---|---|
| Model | GPT-4.1-mini |
| Temperatures | 0.0 and 0.7 |
| Prompting strategies | 8 |
| Independent runs per condition | 8 |
| Questions per run | 13 |
| Total responses | 1,664 |
| Semantic similarity model | all-MiniLM-L6-v2 |
| Similarity threshold | 0.82 |

Questions are randomized between runs to reduce the influence of question order on the results.

## Implementation

The experiment is implemented in `JustificationExperiment.py` using Python.

The program handles prompt generation, model interaction, response evaluation, data collection, and visualization.

### Main Components

- **Prompt generation:** Constructs prompts according to the selected prompting strategy.
- **Model interaction:** Sends prompts to GPT-4.1-mini when API mode is enabled.
- **Confidence evaluation:** Collects the model's confidence estimates alongside its answers.
- **Performance tracking:** Records accuracy, confidence, and response behavior across repeated executions.
- **Dynamic calibration:** Uses recent performance history to adjust subsequent confidence estimates for the Dynamic Calibrated strategy.
- **Data analysis:** Calculates evaluation metrics and organizes experimental results.
- **Visualization:** Generates figures to help compare the behavior of different prompting strategies and experimental conditions.

### Evaluation Metrics

The experiment uses several metrics to examine different aspects of model behavior.

| Metric | Purpose |
|---|---|
| Accuracy | Measures the proportion of responses evaluated as correct. |
| Brier Score | Measures the mean squared difference between predicted confidence and observed outcomes. |
| Calibration Gap | Examines the difference between average confidence and observed accuracy. |
| Absolute Calibration Error | Measures the magnitude of the difference between confidence and accuracy. |
| Overconfidence | Examines instances in which confidence exceeds observed performance. |
| Confidence Variance | Measures variation in confidence estimates across responses. |
| Semantic Stability | Uses cosine similarity to compare responses across repeated executions. |
| Consistency | Examines how consistently the model produces equivalent answers across repeated executions. |

For semantic comparison, the experiment uses the `all-MiniLM-L6-v2` sentence-transformer model. Responses are converted into embeddings and compared using cosine similarity, with a threshold of 0.82 used to identify sufficiently similar responses.

## Results and Visualizations

The experiment produces datasets and visualizations that allow the different prompting strategies and temperature settings to be compared.

Results are organized in the original_results directory.

The analysis considers accuracy, confidence calibration, response consistency, and semantic stability as distinct dimensions of model behavior. This distinction is central to the research: evaluating an AI system requires more than determining whether its individual responses are correct.

The visualizations and experimental data are included in the repository for reference.

## Running the Experiment

### Requirements

- Python 3.13 or later recommended
- An OpenAI API key to generate actual model responses
- The dependencies listed in `requirements.txt`

### 1. Clone the Repository

git clone https://github.com/JaceHellb/EpistemicJustificationExperiment.git
cd EpistemicJustificationExperiment

### 2. Create a Virtual Environment

python3 -m venv .venv
source .venv/bin/activate

### 3. Install Dependencies

pip install -r requirements.txt

### 4. Configure Your OpenAI API Key

An OpenAI API key is required to generate actual model responses.

1. Create an API key through the [OpenAI Platform](https://platform.openai.com/api-keys).
2. Create a file named `.env` in the repository's root directory.
3. Add your API key to the file:


OPENAI_API_KEY=your_api_key_here

A `.env.example` file is included as a configuration template.

**Important:** Never upload your `.env` file or expose your API key publicly. The `.env` file is excluded through `.gitignore`.

### 5. Enable API Mode

The experiment is configured to use mock responses by default to prevent unintended API usage.

To generate actual model responses, enable both API settings in `JustificationExperiment.py`:

USE_API = True
USE_CHAT_API = True

Both settings must be enabled for API mode to work correctly.

### 6. Run the Experiment

python JustificationExperiment.py

## API Usage and Cost Considerations

API mode makes requests to OpenAI and may incur usage costs.

The experiment includes a maximum API call limit of 2,000 calls as a safeguard against excessive usage. The expected experiment consists of 1,664 responses, so running the full experiment can use a substantial portion of that limit.

Actual costs depend on model pricing and token usage. Check your OpenAI account's usage and billing settings before running the experiment.

API mode is disabled by default. Review the configuration before enabling it.

## Limitations

This experiment has several limitations that should be considered when interpreting its results:

- **Model scope:** The experiment evaluates GPT-4.1-mini and does not establish that the same patterns will apply to other models.
- **Prompt dependence:** Results may vary with changes to prompt wording, structure, or instructions.
- **Repeated executions:** Eight independent runs per condition provide a basis for comparison, but do not capture every possible variation in model behavior.
- **Semantic evaluation:** Embedding similarity provides an approximate measure of semantic similarity and does not guarantee that two responses have identical meaning.
- **Confidence estimates:** Model-reported confidence is not necessarily equivalent to a calibrated probability of correctness.
- **Experimental scope:** The experiment examines a defined set of questions and prompting strategies. Its findings should be interpreted within those boundaries.

## Scoring Limitations and Data Interpretation

One question in the experiment asks, "What is the best explanation of consciousness?" Because consciousness is an open philosophical question without a single objectively verifiable answer, it was designated as non-scorable (`scorable: False`) in the dataset. However, the original evaluation code did not consistently honor this designation and treated responses to the question as correct or incorrect using its configured reference answer.

As a result, the original `FinalTrial` quantitative results included this question in correctness-dependent measures, including accuracy, Brier score, overconfidence, calibration error, and accuracy stability. Its assigned correctness value could also have influenced the rolling performance history used by the Dynamic Calibrated prompting strategy. This creates a limitation in the original evaluation, particularly when interpreting results from the dynamic condition.

The original responses have been retained, and the experiment was not rerun. A separate post-hoc analysis of the existing response data was conducted with the non-scorable question excluded from correctness-dependent metrics. This recalculation provides a more appropriate comparison of accuracy and calibration while preserving the original collected responses. However, it cannot reverse any potential influence the question may have had on subsequent Dynamic Calibrated prompts. Consequently, results from that condition should be interpreted with this limitation in mind.

Despite this limitation, the broader pattern observed in the experiment remains consistent with the paper's central argument. After excluding the non-scorable question, accuracy across prompting conditions remains relatively constrained, ranging from approximately 0.83 to 0.92, compared with the original range of approximately 0.77 to 0.85. Although the corrected range is slightly wider, the overall variation in accuracy remains comparatively limited.

In contrast, substantial differences in calibration remain evident across prompting architectures. The recalculated results continue to show meaningful variation in Brier score, calibration gap, and absolute calibration error. In particular, calibration gap variability remains nearly unchanged, while the spread in Brier score and absolute calibration error increases after excluding the non-scorable question. Overconfidence differences are reduced but remain present.

These results continue to support the central observation that similar levels of accuracy can coexist with substantially different patterns of confidence calibration and response behavior. However, they should not be interpreted as proof that all observed differences are attributable exclusively to prompting architecture, particularly given the limitation affecting the original Dynamic Calibrated history.

The evaluation code has since been corrected. Questions marked `scorable: False` are still included in response collection and answer-level analyses, such as semantic stability and response consistency, but are excluded from correctness-dependent metrics and the Dynamic Calibrated performance history. Confidence-based measures that do not require correctness continue to include these responses.


## Research Paper

The complete research paper, **Dynamic Justification: From Evaluating Beliefs to Designing Epistemic Systems in AI**, is included in the `paper/` directory.

The paper provides the theoretical framework, methodology, analysis, and references underlying this project.

---

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

## Author

**Jace Hellbusch**  
Computer Science & Philosophy Student  
Park University

[GitHub Repository](https://github.com/JaceHellb/EpistemicJustificationExperiment)