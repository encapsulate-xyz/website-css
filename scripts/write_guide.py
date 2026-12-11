"""Write a converted guide's words into Notion from a spec (notion/new-row-checklist.md, "Converting a guide — the run").

    python3 scripts/write_guide.py SPEC.json [--dry]

SPEC.json:
    {"guide": "<the Guides Database row id>",
     "backup": "backups/<guide>-guide-<date>.json",            # what guide_steps.py wrote
     "surfaces": {"W": ["In the <wallet> extension", "https://<wallet's site>/"], ...},
     "steps": [["W", "01 · <the action>", "<Body>", "<Watch, or empty>"], ...],
     "row": {"Name", "Step", "Time", "Lede", "meta:description", "meta:title", "Status" (optional)}}

Each step row is matched by its Step number in the backup; a row the team left without one by its Name's "NN · ".
Text goes in as plain text.content; a `…` run becomes inline code (the page's press-to-copy), with no other
annotations sent ("Editing Notion" in CLAUDE.md). Kept in the scratchpad until 2026-12-11, when a cleanup lost it.
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(__file__))
from notion import api

ROOT = os.path.join(os.path.dirname(__file__), "..")


def rich(s):
    out = []
    for i, part in enumerate(re.split(r"`", s)):
        if not part:
            continue
        run = {"type": "text", "text": {"content": part}}
        if i % 2:
            run["annotations"] = {"code": True}
        out.append(run)
    return out


def main(spec_path, dry):
    spec = json.load(open(spec_path))
    back = json.load(open(os.path.join(ROOT, spec["backup"])))
    by_step = {r["Step"] if r["Step"] is not None else int(re.match(r"\s*(\d+)", r["Name"]).group(1)): r
               for r in back["rows"]}
    assert len(by_step) == len(back["rows"]) == len(spec["steps"]), "steps and rows differ"
    for n, (s, name, body, watch) in enumerate(spec["steps"], 1):
        row = by_step[n]
        label, link = spec["surfaces"][s]
        assert name.startswith(f"{n:02d} · "), name
        props = {"Name": {"title": rich(name)}, "Body": {"rich_text": rich(body)}, "Watch": {"rich_text": rich(watch)},
                 "Surface": {"select": {"name": label}}, "Link": {"url": link}, "Step": {"number": n}}
        print(f"{n:2} {row['id']} {name} | {label}")
        if not dry:
            api("PATCH", f"pages/{row['id']}", {"properties": props})
    r = spec["row"]
    props = {"Name": {"title": rich(r["Name"])}, "Step": {"number": r["Step"]}, "Time": {"number": r["Time"]},
             "Lede": {"rich_text": rich(r["Lede"])}, "meta:description": {"rich_text": rich(r["meta:description"])},
             "meta:title": {"rich_text": rich(r["meta:title"])}}
    if "Status" in r:
        props["Status"] = {"select": {"name": r["Status"]}}
    print("row", spec["guide"], r["Name"], r.get("Status", "(status unchanged)"))
    if not dry:
        api("PATCH", f"pages/{spec['guide']}", {"properties": props})


if __name__ == "__main__":
    main(sys.argv[1], "--dry" in sys.argv)
