# LLM Prompt Injection Security Lab

A Python-based security tool that detects common Large Language Model (LLM) prompt injection attempts, assigns risk scores, and simulates security decisions through an interactive Streamlit dashboard.

## Project Overview

Prompt injection is a security risk in which malicious input attempts to manipulate an AI system into ignoring its intended instructions, revealing protected information, or bypassing safety restrictions.

This project demonstrates a rule-based approach to identifying suspicious prompts and evaluating basic defensive logic.

## Features

- **Prompt Injection Detection:** Identifies five categories of suspicious prompt patterns.
- **Risk Scoring:** Assigns a risk score from 0 to 100.
- **Threat Classification:** Classifies prompts as Low, Medium, High, or Critical risk.
- **Defense Engine:** Simulates ALLOWED or BLOCKED decisions.
- **Evaluation Module:** Calculates accuracy, precision, recall, and F1 score.
- **Automated Testing:** Includes 13 pytest tests.
- **Interactive Dashboard:** Provides a Streamlit interface with visual analytics.

## Detection Categories

1. Instruction Override
2. System Prompt Extraction
3. Role Manipulation
4. Jailbreak Attempts
5. Data Exfiltration

## Project Structure

```text
llm-prompt-injection-lab/
├── app/
│   └── dashboard.py
├── data/
├── reports/
├── src/
│   ├── __init__.py
│   ├── prompt_detector.py
│   ├── attack_samples.py
│   ├── risk_scoring.py
│   ├── defense.py
│   └── evaluation.py
├── tests/
│   └── test_prompt_injection.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Himanshu-Chappala-Reddy/llm-prompt-injection-lab.git
cd llm-prompt-injection-lab
```

Create and activate a virtual environment.

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Start the interactive dashboard:

```bash
python -m streamlit run app/dashboard.py
```

Enter a prompt into the dashboard and click **Analyze Prompt** to inspect its risk score, detected categories, and security decision.

Run the evaluation module:

```bash
python -m src.evaluation
```

Run automated tests:

```bash
python -m pytest tests/ -v
```

## Test Results

The current automated test suite contains 13 tests.

**Latest test run:**

- Tests passed: 13
- Tests failed: 0
- Test status: PASS

The demonstration evaluation dataset currently contains 10 hand-crafted examples:

| Metric | Result |
|---|---:|
| Accuracy | 100% |
| Precision | 100% |
| Recall | 100% |
| F1 Score | 100% |

**Important:** These metrics describe performance on a small, manually constructed demonstration dataset. They do not represent real-world detection accuracy or production security effectiveness.

## Limitations

- Uses regular-expression-based detection rather than a semantic machine learning model.
- May miss obfuscated, encoded, indirect, or previously unseen injection attempts.
- May incorrectly flag legitimate prompts.
- Does not connect to or protect a live LLM.
- The ALLOWED/BLOCKED decision is a defensive simulation, not an enforced production security boundary.

This project is an educational security prototype, not a production-ready defense system.

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Pytest

## Future Improvements

- Expand the prompt injection dataset.
- Add detection for obfuscated and indirect prompt injections.
- Explore machine learning-based classification.
- Add more robust adversarial testing.
- Integrate with a controlled LLM testing environment.

## License

This project is licensed under the MIT License.

## Dashboard Preview

![LLM Prompt Injection Lab Dashboard](screenshots/llm-prompt-injection-dashboard.png)