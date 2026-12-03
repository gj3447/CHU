import json
import shutil

import pytest

from check_lean_axioms import ROOT, check, declarations, strip_comments


def copy(tmp_path):
    shutil.copytree(ROOT / "lean", tmp_path / "lean")
    return tmp_path, tmp_path / "lean/axioms.json"


def test_ledger_names_every_axiom_declaration():
    report = check(with_dependencies=False)
    assert report["ok"], report["errors"]
    assert report["files"] == 11 and report["axioms"] == 42
    assert report["by_class"]["base-type"] == 12  # one opaque CHU per file, two in the universe file


def test_parser_ignores_comments_and_qualifies_namespaces():
    text = ("/- axiom hidden : True\n /- nested -/ axiom also_hidden : True -/\n"
            "-- axiom commented : True\nnamespace A.B\naxiom real : True\ntheorem t : True := trivial\nend A.B\n"
            "axiom top(x : Nat) : True\n")
    assert declarations(text) == (["A.B.real", "top"], ["A.B.t"])
    assert strip_comments(text).count("\n") == text.count("\n")


@pytest.mark.parametrize("mutation", ["new-axiom", "stale-entry", "unclassified", "missing-file", "authority"])
def test_ledger_rejects_unreviewed_axioms(tmp_path, mutation):
    root, ledger_path = copy(tmp_path)
    ledger = json.loads(ledger_path.read_text())
    entry = ledger["files"]["lean/AirplaneMan.lean"]["axioms"]
    if mutation == "new-axiom":
        with (root / "lean/AirplaneMan.lean").open("a") as handle:
            handle.write("\naxiom conclusion_assumed : False\n")
    elif mutation == "stale-entry":
        entry["gone"] = {"class": "interface", "note": "removed from source"}
    elif mutation == "unclassified":
        entry["CHU"]["class"] = "proved"
    elif mutation == "missing-file":
        (root / "lean/New.lean").write_text("theorem t : True := trivial\n")
    elif mutation == "authority":
        ledger["authority"] = "USER_PRIMARY"
    ledger_path.write_text(json.dumps(ledger))
    report = check(with_dependencies=False, root=root, ledger_path=ledger_path)
    assert not report["ok"] and report["errors"], mutation
