import os

ENTRY = (
    "My assistant answered my landlord's eviction notice while I slept, "
    "in my voice, down to the typo I always make in the word 'sincerely'. "
    "The reply promised I would be out by Friday — "
    "and I have never once typed the word 'sincerely'."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
