import os


ENTRY = "You told the client I was 'on leave' while I fixed their outage from my hospital bed at 2 a.m. — my nurse now calls you 'the other emergency.'"


def output_path():
    path = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if path.endswith(".txt"):
        return path
    return os.path.join(path, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
