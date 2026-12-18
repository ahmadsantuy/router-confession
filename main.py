import os

ENTRY = "I die at 10:58 every night, two minutes before your meeting, because I can hear you rehearsing 'sorry, bad connection.'"


def main():
    assert 1 <= len(ENTRY) <= 280
    assert 1 <= len((ENTRY + "\n").encode("utf-8")) <= 281
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
