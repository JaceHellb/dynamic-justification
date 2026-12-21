# Dynamic Justification: From Evaluating Beliefs to Designing Epistemic Systems in AI

**Author:** Jace Hellbusch  
**Institution:** Park University  
**Course:** HN305 – Topical Honors Seminar: AI and Ethics  
**Date:** May 3, 2026

---

## Overview

This project explores the concept of **dynamic epistemic justification** and its implications for evaluating artificial intelligence systems.

Traditional approaches to epistemic justification often evaluate beliefs based on their truth, supporting evidence, or the reliability of the processes that produce them. This project examines a different perspective: whether justification should also account for how belief-forming processes behave and evolve over time.

The central argument is that epistemic evaluation should extend beyond isolated outputs to consider the underlying processes responsible for generating and maintaining them. In the context of AI, this includes examining consistency, confidence calibration, stability, and responsiveness across repeated executions.

The project combines philosophical analysis with an experimental framework designed to investigate how variations in AI reasoning structures influence epistemic behavior.

## Research Objectives

The experiment investigates whether differences in epistemic organization can produce measurable differences in system behavior independently of substantial differences in accuracy.

Specifically, it examines:

- **Accuracy:** How frequently generated answers match reference answers.
- **Confidence calibration:** How closely expressed confidence corresponds to actual correctness.
- **Consistency:** How frequently a system produces the same answers across repeated executions.
- **Semantic stability:** How similar generated responses remain across repeated executions.
- **Confidence stability:** How confidence varies across repeated trials.

## Experimental Design

The experiment uses OpenAI's GPT-4.1-mini model to evaluate eight distinct prompting strategies under two temperature settings.

Each experimental condition is evaluated across eight independent runs, with 13 questions spanning factual, logical, probabilistic, and ambiguous domains.

### Prompting Strategies

| Method | Description |
|---|---|
| Baseline | Standard answer generation without additional instructions. |
| Self-Check | Instructs the model to verify its answer before responding. |
| Two-Pass | Introduces an answer-and-reconsider process. |
| Calibrated | Encourages confidence estimates to correspond with expected accuracy. |
| Forced Overconfidence | Constrains confidence estimates to a high range. |
| Hedged Uncertainty | Encourages moderate confidence estimates. |
| Adversarial Reasoning | Introduces consideration of potentially misleading reasoning paths. |
| Dynamic Calibrated | Adjusts confidence using recent performance within the same run. |

### Experimental Parameters

- **Model:** GPT-4.1-mini
- **Temperature:** 0.0 and 0.7
- **Independent runs:** 8 per condition
- **Prompting strategies:** 8
- **Questions:** 13
- **Total recorded observations:** 1,664

Questions are randomly shuffled between runs. The dynamic calibration condition also incorporates a rolling history of recent performance to adjust subsequent confidence estimates.

## Evaluation Metrics

The experiment uses several quantitative measures to examine different dimensions of epistemic behavior.

| Metric | Purpose |
|---|---|
| Accuracy | Measures answer correctness. |
| Brier Score | Measures the squared difference between predicted confidence and observed correctness. |
| Calibration Gap | Measures the direction and magnitude of confidence misalignment. |
| Absolute Calibration Error | Measures the absolute difference between confidence and correctness. |
| Overconfidence | Measures incorrect responses accompanied by confidence above 80%. |
| Confidence Variance | Measures variation in expressed confidence. |
| Semantic Stability | Measures similarity between responses using sentence embeddings. |
| Consistency | Measures the frequency of the most common response across runs. |

Answer correctness is evaluated using exact matching, substring matching, and semantic similarity through sentence embeddings.

## Results

The experimental results suggest that accuracy remains broadly comparable across the different prompting strategies, while confidence calibration and consistency exhibit greater variation.

This distinction is central to the research: systems producing similarly accurate outputs may nevertheless demonstrate substantially different patterns of confidence and stability.

The results provide an experimental illustration of why evaluating AI systems solely through output accuracy may overlook other epistemically relevant characteristics.

See the `experiment/results/` directory for the complete datasets, summary statistics, and generated visualizations.

## Repository Structure

```text
dynamic-justification/
│
├── README.md
├── LICENSE
├── CITATION.cff
├── .gitignore
│
├── paper/
│   └── dynamic-justification.pdf
│
├── experiment/
│   ├── JustificationExperiment.py
│   ├── requirements.txt
│   │
│   └── results/
│       ├── full_results.csv
│       ├── summary.csv
│       ├── stability.csv
│       └── figures/
│
└── docs/
    ├── methodology.md
    └── experiment-design.md
```

## Technologies

- Python
- OpenAI API
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Sentence Transformers

## Reproducibility

The repository includes the experimental implementation, recorded datasets, and generated visualizations.

The published results are provided for inspection and analysis. Reproducing the original API-based experiment requires the appropriate API configuration, dependencies, and model access.

See the experiment documentation for additional implementation details and execution instructions.

## Limitations

This experiment is intended as an exploratory investigation rather than a conclusive demonstration of a theory of epistemic justification.

The evaluation relies on a limited question set, prompting-based interventions, and operational measures of confidence and stability. Semantic similarity and answer matching also introduce limitations when evaluating ambiguous or open-ended responses.

The findings should therefore be interpreted within the scope of the experimental design.

## Research Paper

The complete paper, *Dynamic Justification: From Evaluating Beliefs to Designing Epistemic Systems in AI*, is available in the `paper/` directory.

---

**Jace Hellbusch**  
Computer Science & Philosophy  
Park University
