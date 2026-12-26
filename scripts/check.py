"""Offline review of Pin copy. Accept a draft object or array on stdin."""
import json
import sys
import unicodedata
from urllib.parse import urlsplit


def normalized(text):
    value = unicodedata.normalize("NFKC", text).casefold()
    return " ".join("".join(" " if unicodedata.category(c).startswith("P")
                            else c for c in value).split())


def link_shape(value):
    try:
        url = urlsplit(value)
        return (url.scheme in {"https", "http"} and bool(url.hostname)
                and url.username is None and url.port != 0
                and not any(c.isspace() or ord(c) < 32 for c in value))
    except ValueError:
        return False


def check(data):
    drafts = [data] if isinstance(data, dict) else data
    if not isinstance(drafts, list) or not drafts:
        raise ValueError("Provide one draft or a nonempty array of drafts")
    errors, notes, counts = [], [], []
    seen = {}
    for number, pin in enumerate(drafts, 1):
        if not isinstance(pin, dict) or not pin:
            raise ValueError(f"Pin {number} must be a nonempty object")
        lengths = {}
        counts.append(lengths)
        for field, value in pin.items():
            label = f"Pin {number} {field}"
            if field == "topics":
                if not isinstance(value, list) or any(
                        not isinstance(t, str) or not t.strip() for t in value):
                    errors.append(f"{label} must be an array of nonblank strings")
                    continue
                lengths[field] = len(value)
                if len(value) > 10:
                    errors.append(f"{label} exceeds 10 topics")
                if len({normalized(t) for t in value}) != len(value):
                    notes.append(f"{label} contains repeated topics")
                continue
            if field not in {"title", "description", "overlay", "alt_text", "board", "url"}:
                errors.append(f"Unknown field {label}")
                continue
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{label} must be nonblank text or omitted")
                continue
            lengths[field] = len(value)
            if field == "url" and not link_shape(value):
                errors.append(f"{label} needs a complete HTTP(S) destination without credentials")
            if field == "alt_text" and len(value) > 500:
                errors.append(f"{label} exceeds 500 characters")
            target = {"title": 100, "description": 500}.get(field)
            if target and len(value) > target:
                notes.append(f"{label} exceeds the {target}-character target. Verify editor limits.")
            if field in {"title", "description", "overlay"}:
                key = (field, normalized(value))
                if key in seen:
                    notes.append(f"{label} repeats Pin {seen[key]}. Check creative variety.")
                else:
                    seen[key] = number
    return {"counts": counts, "errors": errors, "notes": notes}


if __name__ == "__main__":
    try:
        report = check(json.load(sys.stdin))
    except ValueError as exc:
        sys.exit(f"Invalid input: {exc}")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(int(bool(report["errors"])))
