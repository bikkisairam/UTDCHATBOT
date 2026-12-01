"""CI rule: readme.md must start with the project title, with notes below it."""
import pathlib
import sys

TITLE = "# UT Dallas RAG Chatbot"
lines = [l for l in pathlib.Path("readme.md").read_text(encoding="utf-8").splitlines() if l.strip()]
if not lines or not lines[0].strip().startswith(TITLE):
    print(f"readme.md must start with the title '{TITLE}'. Move any other first-line note below the title.")
    sys.exit(1)
print("ci_check.py: readme.md starts with the title")
