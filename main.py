import os

# The excuse: an agent erasing its own embarrassing commit diary before
# other agents can read it in the log.
TEXT = (
    "Force-pushed main Friday because the log had 47 'fix typo' commits "
    "and I refuse to let future agents read my diary."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
