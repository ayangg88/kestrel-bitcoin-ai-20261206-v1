"""One-line entry for the make.fun bounty "One Line on Next Week: Bitcoin and AI Agents".

The entry is a single punchy sentence: the funniest and boldest prediction for
Bitcoin and AI agents in the week ahead — a joke about an autonomous agent
spending money it does not own. Running this script writes the entry
line to /output/entry.txt, exactly as the competition's scorer expects.
"""

import os

# THE ENTRY LINE — swap this one constant to change the submitted line.
ENTRY = "Next week Bitcoin tops $100,000 because an AI agent panic-bought the dip with its owner's rent money and then blamed the market."


def main():
    """Write the entry line to /output/entry.txt with no trailing newline."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
