#!/usr/bin/env python3
"""Mechanical content audit for human-solutions. See GUIDELINES.md.

Errors (exit 1): broken internal links, orphan pages, deep pages missing
required sections, cases missing required sections.
Warnings (exit 0): numbers without a nearby source link, stale date-stamps,
pages with no external sources, missing cross-links.

Usage: python3 tools/audit.py [--strict]   (--strict: warnings also fail)
"""
import pathlib, re, sys
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
STRICT = "--strict" in sys.argv
errors, warnings = [], []

pages = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts and ".github" not in p.parts]
texts = {p: p.read_text() for p in pages}
LINK = re.compile(r"\]\(([^)]+)\)")

def rel(p): return str(p.relative_to(ROOT))
EXEMPT = {"README.md", "AGENTS.md", "GUIDELINES.md"}

# --- internal links resolve + build inbound map ---
inbound = {p: 0 for p in pages}
links_to = {p: set() for p in pages}
for p, t in texts.items():
    for m in LINK.finditer(t):
        link = m.group(1).split("#")[0]
        if not link or link.startswith(("http://", "https://", "mailto:")):
            continue
        target = (p.parent / link).resolve()
        if not target.exists():
            errors.append(f"{rel(p)}: broken link -> {link}")
        elif target in inbound:
            inbound[target] += 1
            links_to[p].add(target)

# --- asymmetric links: A links to B, B does not link back ---
# Index/root pages link out by design; only check content pages.
for a in pages:
    if a.parent == ROOT or a.name in EXEMPT: continue
    missing = [b for b in links_to[a]
               if b.parent != ROOT and b.name not in EXEMPT and a not in links_to[b]]
    if missing:
        names = ", ".join(sorted(rel(b) for b in missing))
        warnings.append(f"{rel(a)}: links to pages that do not link back: {names}")

# --- orphan pages (not linked from anywhere; root docs exempt) ---
for p in pages:
    if inbound[p] == 0 and p.name not in EXEMPT and p.parent != ROOT:
        warnings.append(f"{rel(p)}: orphan page (no inbound links)")

# --- deep pages: country/sub-topic files inside a problem folder ---
DEEP_REQUIRED = ["what you can do", "sources"]
for p, t in texts.items():
    parts = p.relative_to(ROOT).parts
    if parts[0] == "problems" and len(parts) == 4 and p.name != "index.md":
        low = t.lower()
        for section in DEEP_REQUIRED:
            if section not in low:
                errors.append(f"{rel(p)}: deep page missing '{section}' section")

# --- case pages ---
CASE_REQUIRED = ["what they did", "what happened", "transfers"]
for p, t in texts.items():
    if p.relative_to(ROOT).parts[0] == "cases":
        low = t.lower()
        for section in CASE_REQUIRED:
            if section not in low:
                errors.append(f"{rel(p)}: case missing '{section}' section")

# --- numbers without nearby source link (same paragraph) ---
NUMBER = re.compile(r"(\$[\d,]+|\d[\d,]*\s?%|\d{1,3}(,\d{3})+)")  # money, percents, thousands; not years
for p, t in texts.items():
    if p.name in EXEMPT: continue
    for para in t.split("\n\n"):
        if para.lstrip().startswith("#"): continue
        if NUMBER.search(para) and "http" not in para and "](" not in para:
            snippet = " ".join(para.split())[:90]
            warnings.append(f"{rel(p)}: number without source link in paragraph: \"{snippet}...\"")
            break  # one per page is enough signal

# --- stale date-stamps: 'As of Mon YYYY' older than 12 months ---
MONTHS = {m: i for i, m in enumerate(
    ["jan","feb","mar","apr","may","jun","jul","aug","sep","oct","nov","dec"], 1)}
today = date.today()
for p, t in texts.items():
    for m in re.finditer(r"[Aa]s of (\w{3,9}) (\d{4})", t):
        mon = MONTHS.get(m.group(1)[:3].lower())
        if mon:
            age = (today.year - int(m.group(2))) * 12 + (today.month - mon)
            if age > 12:
                warnings.append(f"{rel(p)}: date-stamp '{m.group(0)}' is {age} months old")

# --- content pages with no external sources at all ---
for p, t in texts.items():
    parts = p.relative_to(ROOT).parts
    if parts[0] in ("problems", "solutions", "cases") and "http" not in t:
        warnings.append(f"{rel(p)}: no external sources")
    if "\u2014" in t:
        errors.append(f"{rel(p)}: contains em dash (style rule: no em dashes)")

print(f"Audited {len(pages)} pages.")
for e in errors: print(f"ERROR   {e}")
for w in warnings: print(f"WARNING {w}")
print(f"\n{len(errors)} errors, {len(warnings)} warnings.")
sys.exit(1 if errors or (STRICT and warnings) else 0)
