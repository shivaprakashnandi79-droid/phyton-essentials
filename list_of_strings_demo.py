"""
List of strings: list and string operations as they appear in real-world projects.

Each section shows a common task (parsing input, cleaning user data, building
output, reporting) and the list/string operations that solve it.

Run with:  python list_of_strings_demo.py
"""


# ---------------------------------------------------------------------------
# 1. Cleaning raw input: strip, lower, split, filter empties
# ---------------------------------------------------------------------------
def clean_tags(raw: str) -> list[str]:
    """Turn a user-typed tag field like ' Python, web ,,API ' into clean tags."""
    tags = [tag.strip().lower() for tag in raw.split(",")]  # split + normalize
    tags = [tag for tag in tags if tag]                     # drop empty strings
    return sorted(set(tags))                                # de-duplicate and sort


def demo_cleaning() -> None:
    print("== 1. Cleaning input ==")
    raw = " Python, web ,,API , python "
    print("raw:   ", repr(raw))
    print("clean: ", clean_tags(raw))
    print()


# ---------------------------------------------------------------------------
# 2. Parsing log lines: split, slice, startswith, partition
# ---------------------------------------------------------------------------
LOG_LINES = [
    "2026-11-29 10:01:12 INFO  user=alice action=login ok",
    "2026-11-29 10:01:15 WARN  user=bob action=upload size=12MB",
    "2026-11-29 10:02:03 ERROR user=carol action=upload failed: timeout",
    "# comment line that should be skipped",
    "",
    "2026-11-29 10:03:40 INFO  user=alice action=logout ok",
]


def parse_log_line(line: str) -> dict[str, str] | None:
    """Return the fields of a log line, or None for blank/comment lines."""
    line = line.strip()
    if not line or line.startswith("#"):
        return None
    date, time, level, rest = line.split(maxsplit=3)  # first 3 tokens, rest intact
    fields = {"date": date, "time": time, "level": level, "message": rest}
    for token in rest.split():                         # pick out key=value pairs
        if "=" in token:
            key, _, value = token.partition("=")
            fields[key] = value
    return fields


def demo_log_parsing() -> None:
    print("== 2. Parsing log lines ==")
    records = [r for r in map(parse_log_line, LOG_LINES) if r is not None]
    print(f"parsed {len(records)} of {len(LOG_LINES)} lines")

    errors = [r for r in records if r["level"] == "ERROR"]
    print("errors:", [r["user"] for r in errors])

    users = sorted({r["user"] for r in records})         # unique, sorted
    print("users: ", ", ".join(users))
    print()


# ---------------------------------------------------------------------------
# 3. Filtering and searching: in, any, all, index, count, comprehension
# ---------------------------------------------------------------------------
FILENAMES = ["report.pdf", "photo.JPG", "notes.txt", "setup.py", "logo.png", "data.csv"]
IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".gif")


def is_image(filename: str) -> bool:
    return filename.lower().endswith(IMAGE_EXTENSIONS)  # endswith accepts a tuple


def demo_filtering() -> None:
    print("== 3. Filtering and searching ==")
    images = [f for f in FILENAMES if is_image(f)]
    print("images:       ", images)
    print("has csv?      ", any(f.endswith(".csv") for f in FILENAMES))
    print("all lowercase?", all(f == f.lower() for f in FILENAMES))
    print("index of setup.py:", FILENAMES.index("setup.py"))
    print("count of '.' in names:", sum(f.count(".") for f in FILENAMES))
    print()


# ---------------------------------------------------------------------------
# 4. Building strings: join, f-strings, ljust/rjust, format tables
# ---------------------------------------------------------------------------
def render_table(rows: list[list[str]]) -> str:
    """Render rows as an aligned plain-text table, like a CLI report."""
    widths = [max(len(cell) for cell in col) for col in zip(*rows)]  # widest per column
    lines = []
    for row in rows:
        cells = [cell.ljust(width) for cell, width in zip(row, widths)]
        lines.append(" | ".join(cells).rstrip())
    separator = "-+-".join("-" * w for w in widths)
    lines.insert(1, separator)                          # line under the header
    return "\n".join(lines)


def demo_building() -> None:
    print("== 4. Building output ==")
    rows = [
        ["user", "action", "status"],
        ["alice", "login", "ok"],
        ["bob", "upload", "warn"],
        ["carol", "upload", "failed"],
    ]
    print(render_table(rows))
    print()


# ---------------------------------------------------------------------------
# 5. Text transforms: replace, title, slugify, wrap, center
# ---------------------------------------------------------------------------
def slugify(title: str) -> str:
    """Build a URL slug: 'Hello, World! Python 3' -> 'hello-world-python-3'."""
    cleaned = "".join(ch if ch.isalnum() or ch.isspace() else " " for ch in title)
    return "-".join(cleaned.lower().split())            # split() also collapses spaces


def wrap_words(text: str, width: int = 28) -> list[str]:
    """Greedy word wrap, the way a help-text or email body is formatted."""
    lines: list[str] = []
    current = ""
    for word in text.split():
        candidate = f"{current} {word}".strip()
        if len(candidate) <= width:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def demo_transforms() -> None:
    print("== 5. Text transforms ==")
    print("slug:", slugify("Hello, World!  Python 3 -- Basics"))
    for line in wrap_words("Lists and strings are the everyday tools of most Python programs."):
        print(f"|{line.ljust(28)}|")
    print("|" + "centered".center(28, "*") + "|")
    print()


# ---------------------------------------------------------------------------
# 6. Sorting with keys: sorted, key=, reverse, natural-ish ordering
# ---------------------------------------------------------------------------
RELEASES = ["v1.10.0", "v1.2.0", "v1.9.3", "v2.0.0-beta", "v1.2.10"]


def version_key(version: str) -> tuple[int, ...]:
    """Sort 'v1.10.0' after 'v1.9.3' by comparing numeric parts, not text."""
    core = version.lstrip("v").split("-")[0]
    return tuple(int(part) for part in core.split("."))


def demo_sorting() -> None:
    print("== 6. Sorting ==")
    print("plain sorted:  ", sorted(RELEASES))
    print("version sorted:", sorted(RELEASES, key=version_key))
    print("newest first:  ", sorted(RELEASES, key=version_key, reverse=True)[0])
    print()


# ---------------------------------------------------------------------------
# 7. Deduplicate while keeping order, and list mutation basics
# ---------------------------------------------------------------------------
def unique_keep_order(items: list[str]) -> list[str]:
    seen: set[str] = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def demo_mutation() -> None:
    print("== 7. Mutation and order-preserving dedupe ==")
    queue = ["fetch", "parse", "fetch", "save"]
    print("unique:", unique_keep_order(queue))

    queue.append("notify")          # add to end
    queue.insert(0, "start")        # add to front
    queue.remove("fetch")           # removes first occurrence
    last = queue.pop()              # remove and return last item
    print("after edits:", queue, "| popped:", last)

    chunk_size = 2
    batches = [queue[i:i + chunk_size] for i in range(0, len(queue), chunk_size)]
    print("batches:", batches)
    print()


# ---------------------------------------------------------------------------
# 8. Building paths and joining numbered output
# ---------------------------------------------------------------------------
def demo_paths_and_numbering() -> None:
    print("== 8. Paths and numbered output ==")
    parts = ["projects", "web", "static", "css", "site.css"]
    print("path:", "/".join(parts))

    steps = ["install dependencies", "run tests", "build package", "publish"]
    for number, step in enumerate(steps, start=1):
        print(f"  {number}. {step}")

    names = ["Ana", "Ben", "Chen"]
    print("Team: " + ", ".join(names[:-1]) + (" and " + names[-1] if len(names) > 1 else ""))
    print()


# ---------------------------------------------------------------------------
# 9. Validation with assertions: small tests that document expected behavior
# ---------------------------------------------------------------------------
def run_checks() -> None:
    assert clean_tags(" A, a ,, B ") == ["a", "b"]
    assert parse_log_line("   ") is None
    assert parse_log_line("# hi") is None
    assert slugify("  Hi   there!  ") == "hi-there"
    assert unique_keep_order(["b", "a", "b"]) == ["b", "a"]
    assert sorted(["v1.10.0", "v1.9.3"], key=version_key) == ["v1.9.3", "v1.10.0"]
    print("all checks passed")


if __name__ == "__main__":
    demo_cleaning()
    demo_log_parsing()
    demo_filtering()
    demo_building()
    demo_transforms()
    demo_sorting()
    demo_mutation()
    demo_paths_and_numbering()
    run_checks()
