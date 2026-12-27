import os

# Politeness trap: two drops "saved for all of us" becomes the offender's
# job of offering seconds to 24 coworkers. The sting is still running in
# the final word.
ENTRY = (
    "Thank you for leaving two drops in the pot. Since you kindly saved "
    "some for all of us, please ask 24 coworkers if they'd like seconds."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Mode 0644 on the written file only; never chmod the output dir,
    # which the grader owns.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
