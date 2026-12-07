import os
LINE = "It is a tiny change, the tests are green, and if anything breaks we will definitely see it before Monday."
def get_line():
    return LINE
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(get_line() + "\n")
    except OSError:
        pass
    print(get_line())
if __name__ == "__main__":
    main()
