import os

MIN_LENGTH = 1
MAX_LENGTH = 180

SENTENCE_PARTS = [
    "I missed standup because my notes were in the doc,",
    "the doc was in the shared drive,",
    "and the drive asked me to request access from myself.",
]


def build_entry_text():
    return " ".join(SENTENCE_PARTS)


def validate_length(text):
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError("entry length out of allowed range")
    return text


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_text_file(directory, text):
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    return target


def write_entry():
    text = validate_length(build_entry_text())
    try:
        return write_text_file(resolve_output_dir(), text)
    except (PermissionError, OSError):
        fallback_dir = os.path.join(os.getcwd(), "output")
        return write_text_file(fallback_dir, text)


if __name__ == "__main__":
    write_entry()
