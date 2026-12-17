"""Checks index.json for every pull request: the rules in README.md, then that each extension
downloads from GitHub as Beamstream would and has a usable extension.json.

    python3 scripts/check.py            check everything
    python3 scripts/check.py --offline  only the rules, without downloading
"""

import io
import json
import re
import sys
import tarfile
import urllib.request

OFFICIAL_OWNER = "getbeamstream"
ID = re.compile(r"^[a-z0-9][a-z0-9-]*$")
WORD = re.compile(r"^[A-Za-z0-9._-]+$")
SHA = re.compile(r"^[0-9a-f]{40}$")
FIELDS = {"id", "name", "description", "icon", "author", "repo", "path", "ref"}
REQUIRED = ["id", "name", "description", "icon", "author", "repo"]
MAX_ARCHIVE_BYTES = 50_000_000


def rules(entries):
    """The problems with the catalog's fields, as sentences."""
    problems = []
    seen = set()
    for n, entry in enumerate(entries, 1):
        where = f"entry {n} ({entry.get('id', '?')})"
        for field in REQUIRED:
            if not isinstance(entry.get(field), str) or not entry[field].strip():
                problems.append(f"{where}: `{field}` is missing or empty")
        for field in sorted(set(entry) - FIELDS):
            problems.append(f"{where}: unknown field `{field}`")
        ext_id = entry.get("id", "")
        if not ID.match(ext_id):
            problems.append(f"{where}: `id` must be lowercase letters, digits and -")
        if ext_id in seen:
            problems.append(f"{where}: `id` {ext_id} is already used")
        seen.add(ext_id)
        owner, _, name = entry.get("repo", "").partition("/")
        if not (WORD.match(owner) and WORD.match(name) and name != ".."):
            problems.append(f"{where}: `repo` must be owner/name")
        path = entry.get("path")
        if path is not None and not all(WORD.match(p) and p != ".." for p in path.split("/")):
            problems.append(f"{where}: `path` must be folder names separated by /")
        ref = entry.get("ref")
        if owner != OFFICIAL_OWNER and not (isinstance(ref, str) and SHA.match(ref)):
            problems.append(f"{where}: `ref` must be the full 40-character commit SHA for extensions outside {OFFICIAL_OWNER}")
        elif ref is not None and not WORD.match(ref):
            problems.append(f"{where}: `ref` must be a commit SHA or a tag")
        description = entry.get("description", "")
        if description.endswith("."):
            problems.append(f"{where}: `description` should not end with a period")
    names = [e.get("name", "").lower() for e in entries]
    if names != sorted(names):
        problems.append("the list must stay sorted by name")
    return problems


def download(entry):
    """The extension.json inside the entry's archive, or a problem."""
    url = f"https://codeload.github.com/{entry['repo']}/tar.gz/{entry.get('ref') or 'HEAD'}"
    try:
        with urllib.request.urlopen(url, timeout=60) as answer:
            data = answer.read(MAX_ARCHIVE_BYTES + 1)
    except Exception as error:
        return None, f"could not download {url}: {error}"
    if len(data) > MAX_ARCHIVE_BYTES:
        return None, "the archive is over 50 MB, which Beamstream refuses"
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
        members = archive.getnames()
        top = {m.split("/")[0] for m in members}
        if len(top) != 1:
            return None, "the archive is not a GitHub repository"
        folder = top.pop() + ("/" + entry["path"] if entry.get("path") else "")
        try:
            manifest = archive.extractfile(f"{folder}/extension.json")
        except KeyError:
            return None, f"no extension.json in {entry.get('path') or 'the repository root'}"
        try:
            return json.load(manifest), None
        except ValueError as error:
            return None, f"extension.json is not valid JSON: {error}"


def manifest_problems(manifest):
    problems = []
    for field in ("name", "command"):
        if not isinstance(manifest.get(field), str) or not manifest[field].strip():
            problems.append(f"extension.json needs a `{field}`")
    keyword = manifest.get("keyword")
    if keyword is not None and (not keyword or any(c.isspace() for c in keyword)):
        problems.append("extension.json's `keyword` must be one word")
    return problems


def main():
    with open("index.json", encoding="utf-8") as file:
        try:
            catalog = json.load(file)
        except ValueError as error:
            print(f"index.json is not valid JSON: {error}")
            return 1
    entries = catalog.get("extensions") if isinstance(catalog, dict) else None
    if not isinstance(entries, list):
        print('index.json must be {"extensions": [...]}')
        return 1
    problems = rules(entries)
    if "--offline" not in sys.argv and not problems:
        for entry in entries:
            manifest, problem = download(entry)
            found = [problem] if problem else manifest_problems(manifest)
            problems += [f"{entry['id']}: {p}" for p in found]
            print(f"{entry['id']}: {'ok' if not found else 'problem'}")
    for problem in problems:
        print(f"::error file=index.json::{problem}")
    print(f"{len(entries)} extensions, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
