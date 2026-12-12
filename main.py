import os

POPUP = (
    "Restart required to install updates: nothing you asked for, two "
    "buttons moved, your 40 unsaved tabs held hostage — [Restart now] "
    "[Ask again during my presentation]"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(POPUP.encode("utf-8"))


if __name__ == "__main__":
    main()
