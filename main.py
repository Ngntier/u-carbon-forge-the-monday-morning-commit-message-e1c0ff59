"""Write the Monday-morning commit message to entry.txt (stdlib only)."""

import os

LINE = (
    "fix: prod broke Monday 9:04am because the backup cron job spent "
    "the whole weekend deleting the only backup it was supposed to make."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
