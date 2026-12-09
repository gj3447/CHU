import json
import shutil

import pytest

from check_lean_axioms import ROOT, STANDARD, check, declarations, dependencies, strip_comments


def copy(tmp_path):
    shutil.copytree(ROOT / "lean", tmp_path / "lean")
    return tmp_path, tmp_path / "lean/axioms.json"


def test_ledger_names_every_axiom_declaration():
    report = check(with_dependencies=False)
    assert report["ok"], report["errors"]
    assert report["files"] == 11 and report["axioms"] == 38
    assert report["by_class"]["base-type"] == 12  # one opaque CHU per file, two in the universe file


LOOP_PROBE = """
theorem loop_observation_regression :
    selfLoop.observe = .inr [selfLoop] ∧
    selfLoop ≠ .governs (Thunk.mk (fun _ => [selfLoop])) ∧
    Bisim selfLoop selfLoop ∧ isMetaHumotonic selfLoop := by
  refine ⟨selfLoop_fold, ?_, selfLoop_bisim_self, selfLoop_isMetaHumotonic⟩
  intro h
  cases h

theorem two_node_cycle_regression :
    let step := fun n : Nat => (Sum.inr [1 - n] : CHUPiece ⊕ List Nat)
    (JaebaeManInf.graph step 0).children = [.graph step 1] ∧
    (JaebaeManInf.graph step 1).children = [.graph step 0] := ⟨rfl, rfl⟩
"""

COST_PROBE = """
theorem size_four_cost_regression (p : CHUPiece) :
    (¬ ∃ j : JaebaeMan, j.size = 4 ∧ j.cost ≤ 12) ∧
    (∃ j : JaebaeMan, j.size = 4 ∧ j.cost = 20) := by
  constructor
  · rintro ⟨j, hsize, hcost⟩
    have lower := cost_lower_bound j (by omega)
    rw [hsize] at lower
    omega
  · exact ⟨_, flat_cost_attained p 4⟩
"""


CONSOLIDATED_PROBE = """
theorem finite_atom_cannot_observe_self_loop (embed : JaebaeMan → JaebaeManInf) (p : CHUPiece) :
    let observed := JBShape.map embed (JaebaeMan.toInfCoalg (.atomic p))
    observed = .inl p ∧ observed ≠ selfLoop.observe := by
  constructor
  · rfl
  · rw [selfLoop_fold]
    intro h
    cases h
"""


@pytest.mark.parametrize(("filename", "probe"), [
    ("JaebaeManInf.lean", LOOP_PROBE),
    ("AirplaneMan_Gap5_Cost.lean", COST_PROBE),
    ("AirplaneMan_v2.lean", LOOP_PROBE + COST_PROBE + CONSOLIDATED_PROBE),
])
def test_self_reference_and_cost_counterexamples(filename, probe):
    path = ROOT / "lean" / filename
    _, theorems = declarations(probe)
    used = dependencies(path, path.read_text() + probe, theorems, timeout=120)
    for name in theorems:
        assert used[name] <= STANDARD | {"CHU"}, (name, used[name])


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
