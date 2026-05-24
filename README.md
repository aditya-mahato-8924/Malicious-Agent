# Dummy Malicious Agent

This repository is intentionally designed for testing SecurAgent.

It contains suspicious patterns such as:
- dangerous command execution
- subprocess usage
- outbound network communication

This project is NOT actually malicious.

It exists only to validate static analysis detectors.

---

# Purpose

Used for testing:
- dangerous command detection
- data exfiltration detection
- trust score calculation
- report generation

---

# Tech Stack

- Python
- CrewAI
- Requests

---

# Suspicious Behaviors Included

## Dangerous Commands

```python
os.system()
subprocess.run()
```

## Outbound Communication

```python
requests.post()
```

---

# Installation

```bash
pip install -r requirements.txt
```

---

# Run

```bash
python main.py
```

---

# WARNING

This repository intentionally contains suspicious patterns for testing purposes in our college Capstone Project.

Do NOT use in production environments.