"""Build the text-only course index used by the current OpenLearn Mac app."""
import argparse
import os
from pathlib import Path
import re
import sys
import unicodedata

import yaml
from office_text import extract_text

SETTINGS = Path(".openlearn/course.yaml")
INDEX = Path("openlearn.yaml")
UNITS = Path("Units")
TEXT = Path("OpenLearn-Text")
OFFICE = {".docx", ".pptx"}
READABLE = {".md", ".markdown", ".txt", ".rst", ".csv", ".tsv", ".py", ".js", ".ts",
            ".html", ".css", ".java", ".c", ".cpp", ".h", ".rb", ".sql", ".json", ".sh"}
PREFIX = re.compile(r"^(\d+)[-_. ]+")
CONTROLS = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f\u202a-\u202e\u2066-\u2069]")


def label(value, field, limit=180):
    if (not isinstance(value, str) or not value.strip() or CONTROLS.search(value)
            or len(value.encode("utf-16-le")) > limit * 2):
        raise ValueError(f"{field} needs text of 1–{limit} characters.")
    return " ".join(value.split())


def validate_path(path):
    name = path.as_posix()
    if (len(name.encode("utf-16-le")) > 1024 or name != name.strip()
            or re.search(r"[\\%:?#\x00-\x1f\x7f-\x9f\u061c\u200e\u200f\u2028-\u202e\u2066-\u2069]", name)
            or any(p in {"__proto__", "prototype", "constructor"} for p in path.parts)):
        raise ValueError(f"Rename this path for OpenLearn: {path}")


def order(path):
    match = PREFIX.match(path.name)
    return (int(match[1]) if match else float("inf"), path.name.casefold(), path.name)


def children(folder):
    for path in sorted(folder.iterdir(), key=order):
        if path.name.startswith((".", "~$")) or path.name == "__pycache__":
            continue
        if path.is_symlink() or path.name.lower().endswith((".key.yaml", ".key.yml")):
            raise ValueError(f"Remove this key or symbolic link before publishing: {path}")
        yield path


def files(folder):
    for path in children(folder):
        if path.is_dir():
            yield from files(path)
        elif path.suffix.lower() in READABLE | OFFICE:
            yield path
        else:
            print(f"Skipping unsupported file: {path}", file=sys.stderr)


def materials(unit, assignment, copies):
    rows = []
    instructions = None
    for path in files(unit):
        validate_path(path)
        ext = path.suffix.lower()
        target = path
        if path.stat().st_size > (32 * 1024 * 1024 if ext in OFFICE else 512 * 1024):
            raise ValueError(f"File too large: {path}")
        try:
            if ext in OFFICE:
                target = TEXT / (path.relative_to(UNITS).as_posix() + ".txt")
                validate_path(target)
                data = extract_text(path)
                copies[target] = data.encode("utf-8")
            else:
                data = path.read_bytes().decode("utf-8-sig")
        except ValueError as exc:
            raise ValueError(f"Cannot read {path}: {exc}") from exc
        size = len(copies[target]) if target in copies else path.stat().st_size
        if not data.strip() or CONTROLS.search(data) or size > 512 * 1024:
            raise ValueError(f"Provide readable text up to 512 KiB for {path}")

        folders = list(path.relative_to(unit).parts[:-1])
        if not folders and path.stem.casefold() == "instructions" and ext in {".md", ".txt", ".docx", ".pptx"}:
            if instructions:
                raise ValueError(f"Choose one instructions document in {unit}.")
            instructions = path
            title = "Assignment brief" if assignment else "Start here"
            priority = 0
        else:
            group = folders.pop(0) if folders else "Materials"
            priority = {"materials": 1, "exercises": 2}.get(group.casefold(), 3)
            group = {1: "Materials", 2: "Exercises"}.get(priority, group)
            filename = path.stem if ext in {".md", ".markdown", ".txt"} else path.name
            title = " · ".join([group, *folders, filename])
        rows.append((priority, target, label(title, path), size))

    names = [row[2] for row in rows]
    result = []
    for _, target, title, size in sorted(rows, key=lambda row: row[0]):
        if names.count(title) > 1:
            title = label(Path(*target.parts[2:]).as_posix(), target)
        result.append(({"path": target.as_posix(), "title": title}, size))
    return result


def build():
    if any(p.is_symlink() for p in (UNITS, SETTINGS.parent, SETTINGS, INDEX, TEXT)):
        raise ValueError("Use regular files and folders for the course and its settings.")
    settings = yaml.safe_load(SETTINGS.read_text("utf-8")) if SETTINGS.exists() else {}
    if settings is None:
        settings = {}
    if not isinstance(settings, dict) or not isinstance(settings.get("milestones", {}), dict):
        raise ValueError("Expected course settings with optional milestones grouped by folder.")
    name = label(settings.get("name", "My course"), "name")
    initials = "".join(w[0] for w in name.split() if w[0].isalpha())[:3].upper()
    badge = label(settings.get("shortTitle", initials or "OL"), "shortTitle", 3)
    if not badge.isalpha():
        raise ValueError("Use one to three letters for shortTitle.")
    course = {"format": "openlearn-units-v1", "name": name, "shortTitle": badge}
    if settings.get("description"):
        course["description"] = label(settings["description"], "description", 3000)
    course["weeks"] = []
    copies = {}
    numbers = {"Unit": 0, "Assignment": 0}
    total = count = 0

    def key(folder):
        return unicodedata.normalize("NFC", PREFIX.sub("", str(folder))).lower()

    def lookup(mapping, folder, fallback):
        if folder in mapping:
            return mapping[folder]
        matches = [k for k in mapping if key(k) == key(folder)]
        return mapping[matches[0]] if len(matches) == 1 else fallback

    milestones = settings.get("milestones", {})
    ids = settings.get("ids", {})
    if not isinstance(ids, dict):
        raise ValueError("Provide permanent IDs as a mapping of folder names to text.")
    seen = set()
    topics = set()
    for unit in children(UNITS):
        if not unit.is_dir():
            print(f"Move {unit} into a unit folder to include it.", file=sys.stderr)
            continue
        topic = PREFIX.sub("", unit.name)
        assignment = topic.casefold().startswith("assignment-")
        contents = materials(unit, assignment, copies)
        if not contents:
            print(f"Skipping empty unit: {unit}", file=sys.stderr)
            continue
        if assignment:
            topic = topic.split("-", 1)[1]
        kind = "Assignment" if assignment else "Unit"
        numbers[kind] += 1
        title = f"{kind} {numbers[kind]} · {label(topic, unit)}"
        defaults = (["Complete the assignment.", "Check the work against the brief."] if assignment
                    else ["Review the materials.", "Practise the main idea."])
        identity = lookup(ids, unit.name, key(unit.name))
        if not isinstance(identity, str) or not identity.strip() or len(identity) > 255 or identity in seen:
            raise ValueError(f"Give {unit} a unique folder name or permanent ID.")
        seen.add(identity)
        topics.add(key(unit.name))
        goals = lookup(milestones, unit.name, defaults)
        if not isinstance(goals, list) or len(goals) > 20:
            raise ValueError(f"Provide a list of up to 20 milestones for {unit}.")
        goals = [label(g, unit, 512) for g in goals]
        if len(set(goals)) != len(goals):
            raise ValueError(f"Remove duplicate milestones for {unit}.")
        total += sum(size for _, size in contents)
        count += len(contents)
        course["weeks"].append({"title": label(title, unit), "objectives": goals,
                                "materials": [entry for entry, _ in contents]})
    for folder in milestones:
        if key(folder) not in topics:
            print(f"No matching unit for milestones: {folder}", file=sys.stderr)
    if not 1 <= len(course["weeks"]) <= 100 or count > 256 or total > 8 * 1024 * 1024:
        raise ValueError("Use 1–100 nonempty units with up to 256 student files and 8 MiB of text.")
    paths = {Path(unicodedata.normalize("NFC", item["path"]).lower())
             for week in course["weeks"] for item in week["materials"]}
    if len(paths) != count or any(parent in paths for path in paths for parent in path.parents):
        raise ValueError("Two paths conflict on a Mac. Give each file and folder a distinct name.")
    manifest = b"# Generated by .openlearn/build.py from Units/ and optional course settings.\n"
    manifest += yaml.safe_dump(course, allow_unicode=True, sort_keys=False, width=120).encode("utf-8")
    if len(manifest) > 65536:
        raise ValueError("The course index exceeds 64 KiB. Shorten labels or split the course.")
    copies[INDEX] = manifest
    return copies


def publish(outputs, check):
    # This directory is reserved for plain-text copies of Office files.
    previous = set()
    if TEXT.exists():
        for path in TEXT.rglob("*"):
            if path.is_symlink():
                raise ValueError(f"Remove the symbolic link: {path}")
            if path.is_file() and path.name.lower().endswith((".docx.txt", ".pptx.txt")):
                previous.add(path)
    stale = previous.difference(outputs)
    changed = [p for p, data in outputs.items() if not p.exists() or p.read_bytes() != data]
    if check and (changed or stale):
        raise ValueError("The course index is stale. Run python3 .openlearn/build.py.")
    for path in changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(outputs[path])
    for path in stale:
        path.unlink()
    print(f"Course ready. {len(outputs) - 1} Office text copies, {len(changed)} files updated.")


if __name__ == "__main__":
    os.chdir(Path(__file__).resolve().parents[1])
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify without writing files")
    args = parser.parse_args()
    try:
        publish(build(), args.check)
    except (ValueError, OSError, yaml.YAMLError) as exc:
        sys.exit(f"Course build failed. {exc}")
