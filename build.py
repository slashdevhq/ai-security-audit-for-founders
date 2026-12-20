#!/usr/bin/env python3
"""Write CHECKLIST.md, audit.html, three lists in README.md and the first hour in templates/bad-day-plan.md from data/questions.json.

    python3 build.py           write the files
    python3 build.py --check   change nothing, and fail if a file is out of date
"""
import base64
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load():
    return json.loads((HERE / "data/questions.json").read_text(encoding="utf-8"))


def by_rank(data, priority=None):
    return sorted((q for q in data["questions"] if priority in (None, q["priority"])), key=lambda q: q["rank"])


def checklist(data):
    types, areas, total = data["types"], data["areas"], len(data["questions"])
    out = [
        f"# The {total} questions",
        "",
        "**How to use this:** answer yes, no, not sure or doesn't apply. \"Not sure\" is never a yes. The questions are numbered in an easy order to ask them, starting with the first five topics. Fix your open answers in the order of the fix-first list. Both orders are our judgment, not a standard.",
        "",
        "**Look only at accounts, files and sites that belong to your business.** Don't write passwords, keys or recovery codes in your answers.",
        "",
        f"**Last checked: {data['checked']}.** Menus change, so if a step doesn't match your screen, open the linked help page. Prefer to click through it? Open [audit.html](audit.html) on your computer.",
        "",
        "## Fix-first order",
        "",
        "This is for your fixes, not for asking.",
        "",
        "| | Fix | When | " + " | ".join(t["short"] for t in types.values()) + " |",
        "|---:|---|---|" + ":---:|" * len(types),
    ]
    for q in by_rank(data):
        marks = " | ".join("yes" if t in q["applies"] else "" for t in types)
        out.append(f"| {q['rank']} | [{q['action']}](#{q['id']}) | {data['priorities'][q['priority']]['name']} | {marks} |")
    counts = " | ".join(str(sum(t in q["applies"] for q in data["questions"])) for t in types)
    out += [f"| | **Questions to answer** | | {counts} |", "", "If you run more than one kind, answer the questions for each, but shared questions only once.", ""]
    for area in areas:
        out += ["---", "", f"## {area['name']}", ""]
        for q in (q for q in data["questions"] if q["area"] == area["id"]):
            names = [types[t]["name"].lower() for t in types if t in q["applies"]]
            who = "everyone" if len(names) == len(types) else ", ".join(names)
            out += [f'<a id="{q["id"]}"></a>', "", f"### {q['ask']}. {q['question']}", "",
                    f"**{data['priorities'][q['priority']]['name']}** (fix-first number {q['rank']}). For: {who}.", "",
                    f"**Why it matters:** {q['why']}", "", "**How to check:**", ""]
            out += [f"- {step}" for step in q["check"]]
            out += [f"- *{types[t]['name']}:* {note}" for t, note in q.get("byType", {}).items()]
            out += ["", "**How to fix, in this order:**", ""]
            out += [f"{n}. {step}" for n, step in enumerate(q["fix"], 1)]
            if q["careful"]:
                out += ["", f"**Take care:** {q['careful']}"]
            links = ", ".join(f"[{s['title']}]({s['url']})" for s in q["sources"])
            out += ["", f"**Good proof:** {q['proof']}", "", f"**Sources:** {links}", ""]
    out += ["---", "", "Saying yes to everything doesn't prove that you're secure. This is general information, not legal advice. [Back to the guide](README.md)"]
    return "\n".join(out) + "\n"


def page(data):
    """The offline page: the template, the questions, and a policy that allows only this exact code."""
    html = (HERE / "src/audit.template.html").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    html = html.replace("{{DATA}}", payload)

    def digest(tag):
        code = re.search(rf"<{tag}>(.*?)</{tag}>", html, re.S).group(1)
        return "sha256-" + base64.b64encode(hashlib.sha256(code.encode()).digest()).decode()

    policy = f"default-src 'none'; script-src '{digest('script')}'; style-src '{digest('style')}'; base-uri 'none'; form-action 'none'"
    return html.replace("{{POLICY}}", policy)


def fill(text, name, body):
    """Replace what's between <!-- name --> and <!-- /name -->."""
    start, end = f"<!-- {name} -->", f"<!-- /{name} -->"
    before, rest = text.split(start)
    return before + start + "\n" + body + "\n" + end + rest.split(end)[1]


def readme(data):
    types, questions = data["types"], data["questions"]
    today = [f"{q['rank']}. [{q['action']}](CHECKLIST.md#{q['id']})" for q in by_rank(data, "today")]
    matrix = ["| | " + " | ".join(t["short"] for t in types.values()) + " |", "|---|" + "---:|" * len(types)]
    groups = [("The first five", [a["id"] for a in data["areas"] if a["first"]])]
    groups += [(f"{n}. {a['name']}", [a["id"]]) for n, a in enumerate((a for a in data["areas"] if not a["first"]), 1)]
    groups += [("**Total questions**", [a["id"] for a in data["areas"]])]
    for name, ids in groups:
        counts = [str(sum(t in q["applies"] and q["area"] in ids for q in questions)) for t in types]
        matrix.append(f"| {name} | " + " | ".join(c if c != "0" else "none" for c in counts) + " |")
    text = (HERE / "README.md").read_text(encoding="utf-8")
    text = fill(text, "first hour", first_hour(data, links=True))
    return fill(fill(text, "today", "\n".join(today)), "matrix", "\n".join(matrix))


def first_hour(data, links=False):
    def more(step):
        return " (" + ", ".join(f"[{s['title']}]({s['url']})" for s in step["sources"]) + ")" if links and "sources" in step else ""
    return "\n".join(f"{n}. **{s['title']}** {s['text']}{more(s)}" for n, s in enumerate(data["firstHour"], 1))


def bad_day_plan(data):
    return fill((HERE / "templates/bad-day-plan.md").read_text(encoding="utf-8"), "first hour", first_hour(data))


FILES = {"CHECKLIST.md": checklist, "audit.html": page, "README.md": readme, "templates/bad-day-plan.md": bad_day_plan}


def main(args):
    data, stale = load(), []
    for name, make in FILES.items():
        path, text = HERE / name, make(data)
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            stale.append(name)
            if "--check" not in args:
                path.write_text(text, encoding="utf-8")
    print(("Out of date: " if "--check" in args else "Written: ") + ", ".join(stale) if stale else "Everything is up to date.")
    return 1 if stale and "--check" in args else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
