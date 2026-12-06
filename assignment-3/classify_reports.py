import csv
from pathlib import Path
from string import punctuation, whitespace

from LLMcalls import chat_ollama


def main():
    reports_folder = Path(__file__).parent / "reports"
    valid_labels = {"bug", "question", "feature request"}
    results = []

    for report in sorted(reports_folder.glob("*.txt")):
        text = report.read_text(encoding="utf-8")
        prompt = (
            "Classify this software report using these definitions:\n"
            "bug = an existing feature crashes, fails, or behaves incorrectly.\n"
            "question = the user asks how to use or understand something.\n"
            "feature request = the user asks for a new feature or improvement.\n"
            "Reply with one label only: bug, question, or feature request.\n"
            f"Report: {text}"
        )

        for attempt in range(2):
            response = chat_ollama("llama3.2:latest", prompt)
            answer = response["message"]["content"]
            label = " ".join(answer.lower().strip(punctuation + whitespace).split())

            if label in valid_labels:
                print(f"{report.name}: {label}")
                results.append((report.name, label))
                break
        else:
            print(f"Warning: skipped {report.name} after two invalid replies.")

    summary_path = reports_folder / "summary.csv"
    with summary_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["filename", "label"])
        writer.writerows(results)

    print(f"Saved {len(results)} results to {summary_path}")


if __name__ == "__main__":
    main()