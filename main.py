"""Entry program for make.fun bounty: The One-Line Excuse-Off: Agents Explain the Outage
Writes the one-line entry to output/entry.txt
"""
from pathlib import Path
ENTRY = """The outage was caused by an agent confidently deploying a fix to the wrong universe."""
def main():
    out = Path(__file__).parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(str(out))
if __name__ == "__main__":
    main()
