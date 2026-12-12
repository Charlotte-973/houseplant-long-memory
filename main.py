import os

# The houseplant's one line, kept exactly as written; main() writes it verbatim.
LINE = "No need to apologize. I've kept count — nine dry days, two leaves composted — and I'm still the one making excuses for you."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
