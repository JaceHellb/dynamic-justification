# Dynamic Justification: From Evaluating Beliefs to Designing Epistemic Systems in AI

**Author:** Jace Hellbusch  
**Institution:** Park University  
**Course:** HN305 – Topical Honors Seminar: AI and Ethics  
**Date:** May 3, 2026

## Overview

This project explores the concept of **dynamic epistemic justification** and its implications for evaluating artificial intelligence systems.

Traditional approaches to epistemic justification often evaluate beliefs based on their truth, supporting evidence, or the reliability of the processes that produce them. This research examines whether justification should also account for how belief-forming processes behave and evolve over time.

The central argument is that epistemic evaluation should extend beyond isolated outputs to consider the underlying processes responsible for generating and maintaining them. In AI systems, this includes examining consistency, confidence calibration, stability, and responsiveness across repeated executions.

The project combines philosophical analysis with an experimental framework designed to investigate how variations in AI reasoning structures influence epistemic behavior.

## Experimental Design

The experiment uses OpenAI's GPT-4.1-mini model to evaluate eight prompting strategies under two temperature settings (0.0 and 0.7).

Each experimental condition is evaluated across eight independent runs, using 13 questions spanning factual, logical, probabilistic, and ambiguous domains.

The eight prompting strategies include:

- Baseline
- Self-Check
- Two-Pass
- Calibrated
- Forced Overconfidence
- Hedged Uncertainty
- Adversarial Reasoning
- Dynamic Calibrated

The experiment evaluates system behavior across several dimensions, including:

- **Accuracy:** Correctness of generated answers.
- **Brier Score:** Alignment between expressed confidence and actual correctness.
- **Calibration:** Magnitude and direction of confidence misalignment.
- **Consistency:** Frequency of repeated answers across executions.
- **Semantic Stability:** Similarity between generated responses.
- **Confidence Variability:** Changes in expressed confidence across repeated trials.

## Findings

The experimental results suggest that accuracy remains broadly comparable across prompting strategies, while confidence calibration and consistency exhibit greater variation.

This distinction is central to the research: AI systems producing similarly accurate outputs may nevertheless demonstrate substantially different patterns of confidence and stability.

The findings illustrate why evaluating AI systems solely through output accuracy may overlook other epistemically relevant characteristics.

## Research Paper

The complete research paper, *Dynamic Justification: From Evaluating Beliefs to Designing Epistemic Systems in AI*, is available in the `paper/` directory.

## Reproducibility

This repository includes the experimental implementation, recorded datasets, and generated visualizations. Reproducing the original experiment requires the appropriate API configuration, dependencies, and model access.

## Limitations

This experiment is intended as an exploratory investigation rather than a conclusive demonstration of a theory of epistemic justification. Its findings are limited by the size of the question set, prompting-based interventions, and the operational measures used to evaluate confidence and stability.

---

**Jace Hellbusch**  
Computer Science & Philosophy | Park University
