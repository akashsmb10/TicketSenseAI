# TicketSense AI

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://ticketsense-ai-akash.streamlit.app)
[![Tests](https://img.shields.io/badge/Tests-35%20Passed-success?style=for-the-badge)]()
[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)]()


### Hybrid ML and Generative AI for IT Service Desk Intelligence

TicketSense AI is an intelligent service desk triage prototype that
combines classical machine learning, rule-based prioritization and
optional Generative AI to assist IT support teams with ticket
classification, routing recommendations and response drafting.

Built as a portfolio project using synthetic IT support tickets.
The system provides decision support rather than autonomous execution.

## Business Problem

IT service desks receive unstructured support requests that must be
categorized, prioritized and routed to appropriate support teams.

Manual triage can be repetitive, inconsistent and time-consuming.
TicketSense AI demonstrates how ML and Generative AI can assist this
workflow while retaining human oversight.

## Key Features

- Multiclass IT support ticket classification.
- Rule-based incident prioritization.
- Support-team routing recommendations.
- Word and character-level TF-IDF feature extraction.
- Optional live LLM-generated summaries and response drafts.
- Static approved troubleshooting guidance.
- Low-confidence safety gate and manual triage.
- Uncertainty-aware user interface.
- Offline operation and API failure fallback.
- Interactive operations and model evaluation dashboards.
- JSON draft and CSV session exports.
- Human-in-the-loop review requirements.

## System Architecture

```mermaid
flowchart TD
    A[Support Ticket] --> B[Input Validation and Partial Redaction]
    B --> C[TF-IDF Feature Extraction]
    C --> D[Multiclass Logistic Regression]
    B --> E[Rule-Based Priority Detection]
    D --> F{Model Score at Least 0.45?}
    F -->|No| G[Uncertain Category and Manual Triage]
    G --> H[Offline Clarification Response]
    F -->|Yes| I[Suggested Support Team]
    I --> J[Approved Guidance]
    J --> K{External LLM Enabled?}
    K -->|Yes| L[LLM Draft and Schema Validation]
    K -->|No| M[Offline Response Template]
    L -->|API or Validation Failure| M
    L --> N[Human Review]
    M --> N
    H --> N
    E --> N
    N --> O[Dashboard and Export]
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming | Python |
| Machine Learning | scikit-learn |
| NLP | Word and Character TF-IDF |
| Classification | Logistic Regression |
| Model Comparison | Linear SVM, Multinomial Naive Bayes |
| Generative AI | OpenAI-compatible API |
| Validation | Pydantic |
| API Communication | requests |
| Data Processing | pandas |
| User Interface | Streamlit |
| Testing | pytest |

## Ticket Categories

| Category | Example |
|---|---|
| Access | Account lockout or permission issue |
| Application | Software crash or application error |
| Email | Email delivery or mailbox issue |
| Hardware | Laptop, printer or device issue |
| Infrastructure | Server or database outage |
| Network | VPN or connectivity issue |

## Machine Learning Pipeline

The classification pipeline combines word unigram/bigram TF-IDF
features with character 3-5 gram TF-IDF features.

Multiclass Logistic Regression generates category scores used
for classification and suggested routing.

Priority is determined separately using keyword-based rules.

A heuristic model-score threshold of 0.45 determines whether
the system suggests a support team or requests manual triage.

Model scores are not calibrated probabilities of correctness.

## Dataset and Evaluation

The dataset consists of 576 synthetic support tickets across
six categories and 72 distinct issue families.

- Training tickets: 432
- Holdout tickets: 144
- Training issue families: 54
- Holdout issue families: 18
- Three-fold stratified grouped cross-validation
- Vectorizers fitted within each cross-validation fold

The fixed holdout separates issue families rather than randomly
splitting individual wording variations.

### Model Comparison

| Model | CV Macro F1 | Holdout Accuracy | Holdout Macro F1 |
|---|---:|---:|---:|
| Word-only Logistic Regression | 0.582 | 0.889 | 0.886 |
| Combined Logistic Regression | 0.682 | 0.951 | 0.950 |
| Multinomial Naive Bayes | 0.607 | 0.917 | 0.916 |
| Linear SVM | 0.695 | 0.944 | 0.943 |

Logistic Regression was retained for its straightforward
probability-score interface and routing simplicity.

Linear SVM achieved the highest cross-validation macro F1.

The application refits Logistic Regression on all synthetic
rows. Reported evaluation metrics come from separate
training-only model fits.

See data/evaluation.json for detailed evaluation reports.

## Responsible AI and Safety

- Low-score predictions are displayed as Uncertain.
- Unconfirmed raw predictions remain visible for transparency.
- Low-confidence tickets bypass external LLM generation.
- Manual triage requests use grounded offline clarification.
- LLM outputs are validated using Pydantic.
- API failures trigger an offline fallback.
- Approved troubleshooting guidance is static.
- Partial masking reduces some sensitive-text exposure.
- Human review is mandatory.
- No automatic remediation or external ticket assignment.

Partial masking is not a privacy guarantee. Use only synthetic
or non-sensitive tickets.

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Launch the application:

```bash
python -m streamlit run app.py
```

The application supports offline operation without an API key.

For optional live LLM drafting, provide an API key through
the sidebar or the OPENAI_API_KEY environment variable.

Never commit API credentials.

## Reproducibility

Regenerate the synthetic dataset:

```bash
python generate_data.py
```

Reproduce model evaluation:

```bash
python core.py
```

Run the automated test suite:

```bash
python -m pytest -q
```

## Testing and Verification

35 automated tests passed in the local Windows environment,
including six dedicated safety-gate tests.

Verification includes classification, API handling, guardrails,
retry behavior and low-confidence safety behavior.

Local Streamlit testing demonstrated live LLM drafting,
offline operation, critical incident prioritization and
manual triage.

See docs/test_results.txt for the latest test output.

## Limitations

- Synthetic data does not establish real-world performance.
- Shared wording frames and category vocabulary can simplify
  the benchmark.
- Cross-validation and holdout scores differ substantially.
- The word-only baseline also differs in regularization.
- The routing threshold is heuristic and not calibrated.
- Static guidance is not a retrieval-augmented generation system.
- No authentication or persistent database.
- No autonomous agents or production ITSM integration.
- Session exports may contain sensitive text.
- Human validation is required before acting on generated drafts.

## Author

Akash Bailwad

M.Sc. Mathematics and Scientific Computing
National Institute of Technology, Warangal

GitHub: https://github.com/akashsmb10

Developed as an applied Machine Learning, NLP and Generative AI
portfolio project.

