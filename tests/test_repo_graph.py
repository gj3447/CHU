import copy
import json
import subprocess

import pytest
from rdflib import Literal, RDF, URIRef

from chu_dev import DEV, ROOT
from chu_repo import (ENG, REMEDIATION, build, local_jsonld_contexts, query, remediation, scan_syntax_and_links,
                      source_files, validate_graph)


@pytest.fixture(scope="module")
def sources():
    return source_files()


def test_inventory_answers_cover_sources_and_preserve_profile_boundaries(sources):
    dataset, summary = build(sources)
    assert validate_graph(dataset, sources) == []
    rows = {r["path"]: r for r in query(dataset, "files")}
    assert set(rows) == set(sources)
    assert rows["AGENTS.md"]["content"] == rows["CLAUDE.md"]["content"]
    assert rows["AGENTS.md"]["representation"] != rows["CLAUDE.md"]["representation"]
    primary = {p for p, row in rows.items() if row["authority"] == "USER_PRIMARY"}
    assert primary == {p for p in sources if p.startswith("canon/sources/USER_PRIMARY_")}
    assert len(primary) == 14
    assert rows["canon/VM_OS_TARGET.md"]["authority"] == "SECONDARY_AI"
    assert rows["journal/2026-09-29/session.ttl"]["lifecycle"] == "HISTORICAL"
    assert summary["profiles"] == 11
    assets = query(dataset, "assets")
    assert any(r["profile"] == str(ENG["profile-concept-claims"])
               and r["path"] == "philosophy/graph/claims.ttl" and r["role"] == "data"
               for r in assets)
    assert any(r["profile"] == str(ENG["profile-model"]) and r["path"] == "spec/shapes.ttl"
               and r["role"] == "shapes" for r in assets)
    assert any(r["profile"] == str(ENG["profile-storage-research"])
               and r["path"] == "research/storage_atomicity_20261009/results.json" for r in assets)
    assert len(dataset.default_graph) == 0
    for path in ("spec/ontology.ttl", "research/linux_os/shapes.ttl", "journal/2026-09-29/session.ttl"):
        assert len(dataset.graph(URIRef(rows[path]["representation"]))) > 0
    # Reused namespace symbols in an archive cannot change current inventory authority.
    dataset.graph(URIRef(rows["journal/2026-09-29/session.ttl"]["representation"])).add(
        (URIRef(rows["README.md"]["representation"]), ENG.authority, Literal("USER_PRIMARY")))
    assert {r["path"] for r in query(dataset, "files") if r["authority"] == "USER_PRIMARY"} == primary
    assert {r["path"] for r in query(dataset, "source-graphs")} == {
        "dev/catalog.ttl", "philosophy/graph/claims.ttl", "research/linux_os/findings.ttl"}


def test_alias_paths_share_content_but_keep_source_authority_context(sources):
    files = dict(sources)
    primary = "canon/sources/USER_PRIMARY_VM_OS_HSWM_2026-09-30.txt"
    files["docs/source-copy.md"] = files[primary]
    dataset, _ = build(files)
    rows = {r["path"]: r for r in query(dataset, "files")}
    assert rows[primary]["content"] == rows["docs/source-copy.md"]["content"]
    assert rows[primary]["authority"] == "USER_PRIMARY"
    assert rows["docs/source-copy.md"]["authority"] == "SECONDARY_AI"
    assert validate_graph(dataset, files) == []


def test_identical_rdf_bytes_keep_separate_source_contexts_without_blank_node_duplication(sources):
    files = dict(sources)
    files["dev/copy.ttl"] = files["dev/catalog.ttl"]
    config = json.loads(files["engineering/catalog.json"])
    config["profiles"][0]["assets"]["data"].append("dev/copy.ttl")
    files["engineering/catalog.json"] = json.dumps(config).encode()
    dataset, _ = build(files)
    rows = {r["path"]: r for r in query(dataset, "files")}
    original, copied = rows["dev/catalog.ttl"], rows["dev/copy.ttl"]
    assert original["content"] == copied["content"]
    assert original["representation"] != copied["representation"]
    first = dataset.graph(URIRef(original["representation"]))
    second = dataset.graph(URIRef(copied["representation"]))
    assert len(first) == len(second) > 0
    first.add((DEV.catalog, ENG.testMarker, Literal("only first")))
    assert not list(second.triples((None, ENG.testMarker, None)))


def test_open_gaps_are_queryable_and_os_owned_views_are_not_projected(sources):
    dataset, summary = build(sources)
    assert {r["gap"] for r in query(dataset, "gaps")} == {
        str(ENG["gap-legacy-vocabulary"]), str(ENG["gap-research-claims"])}
    # The OS plan, VM evidence and their implementation live in CHU_OS, not in this inventory.
    assert not [p for p in sources if p.startswith(("os/", "plan/"))]
    assert "plan" not in summary and "evidence_freshness" not in summary
    for name in ("plan", "evidence"):
        with pytest.raises(ValueError, match="Unknown repository query"):
            query(dataset, name)
    graph = dataset.graph(ENG.inventory)
    for kind in ("PlanTask", "Gate", "EvidenceBinding"):
        assert not list(graph.subjects(RDF.type, ENG[kind]))


@pytest.mark.parametrize("mutation", ["authority", "missing-file", "fake-cid", "predicate", "check",
                                     "missing-asset", "gap-scope", "missing-gap", "removed-class"])
def test_inventory_rejects_false_metadata(sources, mutation):
    dataset, _ = build(sources)
    graph = dataset.graph(ENG.inventory)
    representation = graph.value(None, DEV.pathView, Literal("README.md"))
    if mutation == "authority":
        graph.set((representation, ENG.authority, Literal("USER_PRIMARY")))
    elif mutation == "missing-file":
        graph.remove((representation, ENG.content, None))
    elif mutation == "fake-cid":
        graph.set((representation, ENG.content, URIRef("urn:sha256:" + "0" * 64)))
    elif mutation == "predicate":
        graph.add((representation, ENG.pretend, Literal(True)))
    elif mutation == "check":
        graph.set((ENG["profile-model"], ENG.validatedBy, DEV.unknown))
    elif mutation == "missing-asset":
        binding = next(graph.subjects(RDF.type, ENG.AssetBinding))
        graph.remove((binding, None, None))
    elif mutation == "gap-scope":
        graph.set((ENG["gap-research-claims"], ENG.scope, Literal("everything was verified")))
    elif mutation == "missing-gap":
        graph.remove((ENG["gap-legacy-vocabulary"], None, None))
    elif mutation == "removed-class":
        # A class withdrawn with the OS plan must not come back unnoticed; no predicate is involved.
        graph.add((URIRef("https://github.com/gj3447/CHU/plan#T06"), RDF.type, ENG.PlanTask))
    assert validate_graph(dataset, sources), mutation


@pytest.mark.parametrize("mutation", ["unclassified", "unprofiled-rdf", "missing-asset", "unknown-check", "duplicate-id"])
def test_catalog_rejects_silent_omissions(sources, mutation):
    files = dict(sources)
    config = copy.deepcopy(json.loads(files["engineering/catalog.json"]))
    if mutation == "unclassified":
        files["unclassified.txt"] = b"new"
    elif mutation == "unprofiled-rdf":
        files["dev/unprofiled.ttl"] = b"<urn:a> <urn:b> <urn:c> ."
    elif mutation == "missing-asset":
        config["profiles"][0]["assets"]["data"].append("dev/missing.ttl")
    elif mutation == "unknown-check":
        config["profiles"][0]["checks"] = ["missing"]
    elif mutation == "duplicate-id":
        config["collections"].append(config["collections"][0])
    files["engineering/catalog.json"] = json.dumps(config).encode()
    with pytest.raises(ValueError):
        build(files)


def test_syntax_and_owned_link_check_does_not_follow_workspace_or_web():
    files = {"README.md": b"[yes](docs/ok.md) [no](docs/missing.md) [sibling](../other/x.md) [web](https://example.com/x)",
             "docs/ok.md": b"# okay"}
    scan = scan_syntax_and_links(files)
    assert scan["broken_local_links"] == [{"source": "README.md", "target": "docs/missing.md"}]
    assert scan["workspace_links_not_checked"] == 1


@pytest.mark.parametrize("document", [
    {"@context": "https://example.invalid/context"},
    {"@graph": [{"@context": [None, "https://example.invalid/nested"]}]},
    {"@context": {"@import": "https://example.invalid/imported"}},
])
def test_inventory_jsonld_never_dereferences_remote_contexts(document):
    with pytest.raises(ValueError, match="contexts"):
        local_jsonld_contexts(document)


def test_repo_cli_works_outside_checkout_and_has_bounded_queries(tmp_path):
    result = subprocess.run([str(ROOT / "chu"), "repo", "query", "files", "--path", "spec/IDENTITY.md", "--json"],
                            cwd=tmp_path, capture_output=True, text=True, timeout=60)
    assert result.returncode == 0, result.stdout + result.stderr
    rows = json.loads(result.stdout)
    assert len(rows) == 1 and rows[0]["path"] == "spec/IDENTITY.md"


def unstarted(sources):
    """The plan with every node reset to pending, so these tests do not move as work is finished."""
    files = dict(sources)
    plan = json.loads(files[REMEDIATION])
    for node in plan["nodes"]:
        node["status"] = "pending"
        node.pop("decision_source", None)
    files[REMEDIATION] = json.dumps(plan).encode()
    return files, plan


def test_current_remediation_graph_is_valid(sources):
    errors, view = remediation(sources)
    assert errors == [] and set(view["coverage"])


def test_remediation_graph_answers_ready_work_user_decisions_and_coverage(sources):
    files, plan = unstarted(sources)
    errors, view = remediation(files)
    assert errors == []
    nodes = {n["id"]: n for n in plan["nodes"]}
    # Ready work never waits on the user; only the user's own nodes do.
    assert view["ready"] and all(nodes[uid]["kind"] != "decision" for uid in view["ready"])
    assert set(view["awaiting_user"]) == {uid for uid, n in nodes.items() if n["kind"] == "decision"}
    assert view["blocked_by_decision"] == {"P4": ["D3"]}  # the only work that waits on the user
    assert set(view["coverage"]) == {f["id"] for f in plan["findings"]}
    assert view["coverage"]["F01"]["tasks"] == ["L1", "L2", "L4"]
    assert view["coverage"]["F06"] == {"kind": "missing", "tasks": ["P3", "P4"], "decisions": ["D3"], "closed": False}
    assert all(node["method"] for node in view["nodes"].values())
    assert any(row["nodes"] == ["R1", "R2"] and "docs/agent-rules/routes.json" in row["paths"]
               for row in view["same_file_unordered"])
    assert not any({"L1", "L2"} == set(row["nodes"]) for row in view["same_file_unordered"])


@pytest.mark.parametrize("mutation", [
    "cycle", "unknown-endpoint", "orphan", "duplicate", "uncovered-finding", "unknown-finding",
    "primary-target", "missing-target", "agent-closes-decision", "fake-decision-source",
    "done-before-prerequisite", "done-without-output", "authority", "empty-gate", "self-edge", "method"])
def test_remediation_graph_rejects_false_plans(sources, mutation):
    files, plan = unstarted(sources)
    nodes = {n["id"]: n for n in plan["nodes"]}
    if mutation == "cycle":
        plan["hyperedges"].append({"id": "X", "type": "requires", "tail": ["V2"], "head": ["L1"]})
    elif mutation == "unknown-endpoint":
        plan["hyperedges"][0]["head"].append("ZZ")
    elif mutation == "orphan":
        plan["nodes"].append({**nodes["O1"], "id": "O9"})
    elif mutation == "duplicate":
        plan["nodes"].append(dict(nodes["O1"]))
    elif mutation == "uncovered-finding":
        nodes["R1"]["addresses"] = ["F08"]
    elif mutation == "unknown-finding":
        nodes["R1"]["addresses"] = ["F99"]
    elif mutation == "primary-target":
        nodes["R4"]["targets"].append("canon/sources/USER_PRIMARY_CHU_THREE_THESES_2026-10-20.txt")
    elif mutation == "missing-target":
        nodes["R4"]["targets"].append("canon/NOT_THERE.md")
    elif mutation == "agent-closes-decision":
        nodes["D3"]["status"] = "done"
    elif mutation == "fake-decision-source":
        nodes["D3"].update(status="done", decision_source="philosophy/CLAIMS.md")
    elif mutation == "done-before-prerequisite":
        nodes["P3"]["status"] = "done"
    elif mutation == "done-without-output":
        nodes["P2"].update(status="done", creates=["philosophy/NOT_THERE.md"])
    elif mutation == "method":
        nodes["R1"]["method"] = "wizard"
    elif mutation == "authority":
        plan["authority"] = "USER_PRIMARY"
    elif mutation == "empty-gate":
        plan["hyperedges"] = [e for e in plan["hyperedges"] if "V1" not in e["head"]]
    elif mutation == "self-edge":
        plan["hyperedges"][0]["tail"].append("L2")
    files[REMEDIATION] = json.dumps(plan).encode()
    errors, view = remediation(files)
    assert errors and view == {}, mutation


def test_a_decision_closes_with_a_preserved_user_source_and_unblocks_only_its_dependents(sources):
    files, plan = unstarted(sources)
    next(n for n in plan["nodes"] if n["id"] == "D3").update(
        status="done", decision_source="canon/sources/USER_PRIMARY_CHU_PHILOSOPHY_FIRST_2026-10-12.txt")
    files[REMEDIATION] = json.dumps(plan).encode()
    errors, view = remediation(files)
    assert errors == []
    assert "P4" not in view["ready"]  # an AND gate: the user's approval alone does not start it without P3
    assert view["awaiting_user"] == [] and view["blocked_by_decision"] == {}
