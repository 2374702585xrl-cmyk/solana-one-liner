import os

LINE = "Solana: where 'I'll send it in a minute' is an insult, because the network settles before you've finished the sentence."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Entry for the make.fun bounty: The Solana One-Liner Open (final)
