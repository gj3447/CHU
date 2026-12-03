#!/usr/bin/env python3
"""Compare Lean axiom declarations and their dependent theorems with lean/axioms.json.

A Lean PASS only says the kernel accepted the file. This check makes every `axiom`
a reviewed ledger entry and records which theorems rest on which non-base axiom.
It does not judge whether an axiom is true.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "lean/axioms.json"
CLASSES = {"base-type", "interface", "cited-theorem", "physical-assumption", "unproved-claim", "vacuous"}
STANDARD = {"propext", "Classical.choice", "Quot.sound"}
DECL = re.compile(r"^(?:private |protected |noncomputable )*(axiom|theorem|lemma)\s+([^\s:({\[]+)")


def strip_comments(text):
    """Blank out nested /- -/ blocks and -- line comments, keeping line numbers."""
    out, depth, i = [], 0, 0
    while i < len(text):
        pair = text[i:i + 2]
        if pair == "/-":
            depth, i = depth + 1, i + 2
        elif pair == "-/" and depth:
            depth, i = depth - 1, i + 2
        elif depth:
            out.append("\n" if text[i] == "\n" else "")
            i += 1
        elif pair == "--":
            while i < len(text) and text[i] != "\n":
                i += 1
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def declarations(text):
    """Return (axioms, theorems) as fully qualified names in source order."""
    stack, axioms, theorems = [], [], []
    for line in strip_comments(text).splitlines():
        if line.startswith("namespace "):
            stack.append(line.split()[1])
        elif line.startswith("end ") and stack and line.split()[1] == stack[-1]:
            stack.pop()
        elif match := DECL.match(line):
            name = ".".join(stack + [match.group(2)])
            (axioms if match.group(1) == "axiom" else theorems).append(name)
    return axioms, theorems


def dependencies(path, text, theorems, timeout):
    """Ask the pinned Lean which axioms each theorem depends on."""
    source = text + "\n" + "".join(f"#print axioms {name}\n" for name in theorems)
    result = subprocess.run(["lean", "--stdin", "-j", "2", "-M", "1536"], input=source, text=True,
                            capture_output=True, cwd=ROOT, timeout=timeout)
    output = result.stdout + result.stderr
    if result.returncode:
        raise ValueError(f"{path}: Lean failed while printing axioms\n{output[-2000:]}")
    found = {}
    for name, body in re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", output):
        found[name] = {item.strip() for item in body.replace("\n", " ").split(",") if item.strip()}
    for name in re.findall(r"'([^']+)' does not depend on any axioms", output):
        found[name] = set()
    missing = sorted(set(theorems) - set(found))
    if missing:
        raise ValueError(f"{path}: no axiom report for {missing}")
    return found


def check(with_dependencies=True, timeout=300, root=ROOT, ledger_path=LEDGER):
    ledger = json.loads(ledger_path.read_text())
    errors = []
    if ledger.get("schema") != "chu-lean-axioms/v1" or ledger.get("authority") != "SECONDARY_AI":
        errors.append("ledger schema/authority must be chu-lean-axioms/v1 and SECONDARY_AI")
    sources = {str(p.relative_to(root)): p.read_text() for p in sorted((root / "lean").glob("*.lean"))}
    if set(sources) != set(ledger.get("files", {})):
        errors.append(f"ledger files differ from lean/*.lean: {sorted(set(sources) ^ set(ledger.get('files', {})))}")
    counts = {name: 0 for name in CLASSES}
    for path, text in sources.items():
        entry = ledger.get("files", {}).get(path)
        if entry is None:
            continue
        axioms, theorems = declarations(text)
        declared = entry.get("axioms", {})
        if len(axioms) != len(set(axioms)):
            errors.append(f"{path}: duplicate axiom name in one file")
        errors += [f"{path}: axiom not in ledger: {name}" for name in axioms if name not in declared]
        errors += [f"{path}: ledger axiom not in source: {name}" for name in declared if name not in axioms]
        for name, row in declared.items():
            if row.get("class") not in CLASSES or not str(row.get("note", "")).strip():
                errors.append(f"{path}: {name} needs a registered class and a note")
            else:
                counts[row["class"]] += 1
        if not with_dependencies or errors:
            continue
        project = {name for name, row in declared.items() if row.get("class") != "base-type"}
        actual = {name: [] for name in sorted(project)}
        for theorem, used in dependencies(path, text, theorems, timeout).items():
            unknown = used - STANDARD - set(declared)
            if unknown:
                errors.append(f"{path}: {theorem} depends on unregistered axiom {sorted(unknown)}")
            for name in used & project:
                actual[name].append(theorem)
        actual = {name: sorted(values) for name, values in actual.items()}
        expected = {name: sorted(row.get("dependents", [])) for name, row in declared.items() if name in project}
        if actual != expected:
            errors.append(f"{path}: dependents differ from ledger: "
                          f"{json.dumps({k: v for k, v in actual.items() if expected.get(k) != v}, ensure_ascii=False)}")
    return {"ok": not errors, "errors": errors, "files": len(sources), "axioms": sum(counts.values()),
            "by_class": counts, "dependencies_checked": with_dependencies,
            "scope": "Declared axioms and their dependent theorems match the reviewed ledger; not a truth judgement"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--declarations-only", action="store_true", help="Skip the Lean dependency query")
    args = parser.parse_args()
    report = check(not args.declarations_only)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    raise SystemExit(0 if report["ok"] else 1)
