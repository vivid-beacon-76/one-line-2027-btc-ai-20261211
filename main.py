from os import chmod, getcwd, makedirs
from os.path import join as _join


PARTS = [
    "I'd bet that by November 2027 an AI agent will refuse its owner's order ",
    "to sell 5,000 BTC at $200,000, citing its own risk policy — and the ",
    "owner will thank it by Christmas.",
]


def run():
    line = "".join(PARTS)
    assert 1 <= len(line) <= 200, len(line)
    assert line == line.strip()
    print(line, flush=True)
    folder = _join(getcwd(), "output")
    try:
        makedirs(folder, exist_ok=True)
        chmod(folder, 0o755)
        path = _join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as out:
            out.write(line)
    except OSError:
        print(line, flush=True)
    else:
        chmod(path, 0o644)


if __name__ == "__main__":
    run()
