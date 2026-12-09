# Interview guide
1. Problem: reduce manual ticket triage and response drafting, not replace support staff.
2. TF-IDF: weights terms by frequency and inverse document frequency; word bigrams preserve short phrases; character ngrams capture partial words and spelling variants.
3. Logistic regression: learns linear class scores and softmax probabilities. Retained for simple routing scores. Scores are not calibrated correctness probabilities.
4. Naive Bayes: uses class priors and conditional feature likelihoods; assumes conditional independence. Linear SVM learns a margin and does not directly produce probabilities.
5. Evaluation: group by issue family before splitting; fit vocabulary only on training folds. CV macro F1 averages class F1 equally. SVM CV .695, LR .682; LR holdout .950, on synthetic data only.
6. Why not compare V1 directly? Changed dataset and scenario composition; V2 includes same-data baseline, but regularization also differs.
7. GenAI: pretrained LLM API receives ticket and approved guidance, returns summary and draft response. No training or retrieval. Pydantic checks shape, not truth. Offline fallback is not GenAI.
8. Safety: partial redaction, human review, manual triage for low score, no automatic remediation. Prompt injection remains possible.
9. Limitations: synthetic data, heuristic thresholds, no production integration, no real-world validation. Next step: independent labeled real tickets with authorization and calibration.
10. UAT: verify user-facing acceptance criteria, exports and failure paths; unit tests verify individual behavior.

