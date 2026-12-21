#!/usr/bin/env python3
"""Compare a hosted page with its source artifact, or rebuild it from the artifact.

  sync_doc.py status                 list docs, source links, last synced versions
  sync_doc.py compare <path>         content diff, local page vs last-read artifact
  sync_doc.py rebuild <path>         replace page body with the artifact's (keeps local <head>)
  sync_doc.py mark <path> <version>  record the version just synced

<path> is the catalog.js path, e.g. solea/proposal. compare and rebuild need the
artifact to have been read with an artifact tool first: they take its HTML from
the Claude Code session transcript, so it never has to be retyped.
Exit code of compare: 0 same, 1 differs, 2 error.
"""
import difflib, glob, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = os.path.join(HERE, "..", "sources.json")
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))


def die(msg):
    print(msg, file=sys.stderr)
    sys.exit(2)


def load():
    with open(SOURCES) as f:
        return json.load(f)


def entry(path):
    docs = load()["docs"]
    path = path.strip("/")
    if path not in docs:
        die(f"{path} not in sources.json. Known: {', '.join(docs)}")
    return path, docs[path]


def reads(obj):
    """Yield (slug, version, html) for each artifact read inside a transcript record."""
    if isinstance(obj, dict):
        for v in obj.values():
            yield from reads(v)
    elif isinstance(obj, list):
        texts = [x.get("text", "") for x in obj if isinstance(x, dict)]
        meta = next((t for t in texts if t.startswith("{") and '"slug"' in t), None)
        if meta:
            for t in texts:
                m = re.match(r"\s*<(untrusted-document-\w+)>(.*)</\1>\s*$", t, re.S)
                if m and "<!doctype" in m[2][:200].lower():
                    try:
                        info = json.loads(meta)
                    except ValueError:
                        continue
                    yield info.get("slug"), info.get("version"), info, m[2]
        for v in obj:
            yield from reads(v)


def artifact(slug):
    files = glob.glob(os.path.expanduser("~/.claude/projects/*/*.jsonl"))
    for path in sorted(files, key=os.path.getmtime, reverse=True)[:40]:
        found = None
        with open(path, errors="replace") as f:
            for line in f:
                if slug not in line or "untrusted-document-" not in line:
                    continue
                try:
                    record = json.loads(line)
                except ValueError:
                    continue
                for s, version, info, html in reads(record):
                    if s == slug:
                        found = (version, info, html)
        if found:
            version, info, html = found
            if "next_offset" in info or "</html>" not in html[-200:]:
                die("Last read was only part of the page. Read it whole, or compare by hand.")
            return version, html
    die(f"No read of artifact {slug} in recent transcripts. Read it with the artifact tool first.")


def split(html):
    """Return (css, body). Drops host wrapper, head links and metas."""
    html = re.sub(r"^.*?<title>", "<title>", html, count=1, flags=re.S | re.I) if "claude:viewport" in html else html
    css = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", html, re.S | re.I))
    body = re.sub(r"<style[^>]*>.*?</style>", "", html, flags=re.S | re.I)
    body = re.sub(r"<title>.*?</title>", "", body, flags=re.S | re.I)
    body = re.sub(r"<!doctype[^>]*>|</?(?:html|head|body)\b[^>]*>|<(?:meta|link)\b[^>]*>", "", body, flags=re.I)
    return css, body.strip()


def prettier(text, parser):
    run = subprocess.run(
        ["npx", "--yes", "prettier", "--no-config", "--print-width", "100", "--parser", parser],
        input=text, capture_output=True, text=True, cwd=REPO,
    )
    if run.returncode:
        die("prettier failed: " + run.stderr[-500:])
    return run.stdout


def tokens(css, body):
    """Lines that ignore wrapping, so only content differences show."""
    out = []
    for script in re.split(r"(<script.*?</script>)", prettier(body, "html"), flags=re.S):
        flat = re.sub(r"\s+", " ", script)
        if script.startswith("<script"):
            flat = re.sub(r",? ?([}\])])", r"\1", re.sub(r"([{\[(]) ", r"\1", flat))
            out += re.split(r"(?<=[;{}]) ", flat)
        else:
            flat = re.sub(r"\s*(<[^>]+>)\s*", r"\n\1\n", flat)
            out += flat.split("\n")
    out += ["[css] " + l.strip() for l in prettier(css, "css").split("\n")]
    return [l.strip() for l in out if l.strip() and l.strip() != "[css]"]


def compare(path):
    path, doc = entry(path)
    if doc["kind"] != "page":
        die(f"{path} is a {doc['kind']}: compare by hand, see SKILL.md.")
    version, html = artifact(doc["slug"])
    with open(os.path.join(REPO, path, "index.html")) as f:
        local = f.read()
    a, b = tokens(*split(local)), tokens(*split(html))
    diff = list(difflib.unified_diff(a, b, "hosted page", f"artifact {version}", n=1, lineterm=""))
    print(f"{path}: artifact version read {version}, last synced {doc['syncedVersion']}")
    for fix in doc.get("localFixes", []):
        print(f"  keep local fix: {fix}")
    print("\n".join(diff) if diff else "Content identical.")
    sys.exit(1 if diff else 0)


def rebuild(path):
    path, doc = entry(path)
    if doc["kind"] != "page":
        die(f"{path} is a {doc['kind']}: edit by hand.")
    version, html = artifact(doc["slug"])
    page = os.path.join(REPO, path, "index.html")
    with open(page) as f:
        local = f.read()
    head = re.match(r".*?<body[^>]*>", local, re.S | re.I)
    if not head:
        die("Local page has no <body> tag.")
    with open(page, "w") as f:
        f.write(head[0] + "\n" + split(html)[1] + "\n</body>\n</html>\n")
    subprocess.run(["npx", "--yes", "prettier", "--write", page], cwd=REPO, check=True, capture_output=True)
    print(f"{path}: body rebuilt from {version}. CSS and <head> untouched.")
    for fix in doc.get("localFixes", []):
        print(f"  reapply local fix: {fix}")


def mark(path, version):
    data = load()
    path, _ = entry(path)
    data["docs"][path]["syncedVersion"] = version
    with open(SOURCES, "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"{path}: marked {version}")


def status():
    docs = load()["docs"]
    for path, d in docs.items():
        print(f"{path}\n  {d['kind']} · {d['reader']} · {d['slug']} · {d['url']}\n  synced {d['syncedVersion']}")
    with open(os.path.join(REPO, "catalog.js")) as f:
        hosted = [p.strip("/") for p in re.findall(r'^\s*path:\s*"([^"]+)"', f.read(), re.M)]
    for p in hosted:
        if p not in docs:
            print(f"{p}\n  NO SOURCE RECORDED")
    for p in docs:
        if p not in hosted:
            print(f"{p}\n  in sources.json but not in catalog.js")


if __name__ == "__main__":
    args = sys.argv[1:]
    commands = {"status": (status, 0), "compare": (compare, 1), "rebuild": (rebuild, 1), "mark": (mark, 2)}
    if not args or args[0] not in commands or len(args) - 1 != commands[args[0]][1]:
        die(__doc__)
    commands[args[0]][0](*args[1:])
