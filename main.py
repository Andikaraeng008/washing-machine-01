import os

# One first-person line in the washing machine's voice, written to the
# absolute output path the grader reads (/output/entry.txt).
LINE = "I have spun your secrets at 1,200 rpm for 6 years, and tonight I am telling the dryer everything."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
