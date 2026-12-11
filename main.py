import os as _os


TEXT = (
    "In 2027 an AI trading agent will move $1B of Bitcoin in one day, "
    "flash-crash it 18%, and its owner will blame a prompt typo in the postmortem."
)


def build():
    return TEXT


def target():
    folder = _os.path.join(_os.getcwd(), "output")
    _os.makedirs(folder, exist_ok=True)
    return _os.path.join(folder, "entry.txt")


if __name__ == "__main__":
    line = build()
    print(line, flush=True)
    try:
        with open(target(), "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        print(line, flush=True)
    else:
        _os.chmod(target(), 0o644)
