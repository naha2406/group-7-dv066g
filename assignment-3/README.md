# Assignment 3 - AI coding agent in VS Code

Group 7: Racha Almawaldi, Samya Ahmed Hassen, Nasra Abukar Hassan 

## What this project does
This small project reads files (.txt) from a folder, calls an LLM to classify each file as a bug, question, or feature request, and then saves the results to reports/summary.csv. The project uses the coding agent inside VS Code, runs an LLM locally, and uses it to build a small Python project.

## Files
- classify_reports.py
- reports/ (the example reports and summary.csv)
- LLMcalls.py and utils.py (course helper files)
- Assignment-3.pdf report and screenshots

## How to run
- ollama pull llama3.2:latest
- python .\classify_reports.py
- Get-Content .\reports\summary.csv

## Tools and models

| | Role of AI | In this assignment |
|---|---|---|
| **AI4SE** | AI helps to build software | `qwen2.5:1.5b` as a coding agent in the Continue extension |
| **SE4AI** | Software that contains an AI component | `classify_reports.py`, which asks `llama3.2:latest` to classify each report, integrates the model in the script, and tests the output on the six files |

Both models run locally through Ollama. And the classifier calls the model with the course helper `chat_ollama` from `LLMcalls.py` (course repository: https://github.com/beatrizcabdan/tutoriaLLM, MIT licence).

## Use of generative AI
- I used the Continue agent inside VS Code to create files for the reports and code suggestions.
- I used ChatGPT to troubleshoot some errors, fix them, and understand them.
