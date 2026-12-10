"""SINAPSE — tests for community semantic summaries (POC, ISSUE GraphRAG).

Covers REQ-01..REQ-03 of the trilho 2026-12-10-sinapse-poc:
build_summaries fills the orphan ``community_summaries`` table with a
deterministic extractive provider; ``community-summary`` and ``ask``
(local/global) answer from the CLI; the MCP tool ``community_ask`` exists;
doctor reports igraph/summaries staleness.
"""

import json
import sqlite3
from pathlib import Path

import pytest

from code_review_graph.communities import detect_communities, store_communities
from code_review_graph.graph import GraphStore
from code_review_graph.parser import NodeInfo


def _store(tmp_path: Path) -> GraphStore:
    return GraphStore(tmp_path / "graph.db")


def _node(node_id: int, name: str, kind: str = "Function", file_path: str = "src/a.py"):
    from code_review_graph.graph import GraphNode
    from code_review_graph.parser import NodeInfo

    info = NodeInfo(
        kind=kind,
        name=name,
        file_path=file_path,
        line_start=1,
        line_end=2,
        language="python",
        is_test=False,
    )
    store_upsert = getattr(_node, "_store", None)
    qn = f"{file_path}::{name}"
    if store_upsert is not None:
        node_id = store_upsert.upsert_node(info, "fixture")
    return GraphNode(
        id=node_id,
        kind=kind,
        name=name,
        qualified_name=qn,
        file_path=file_path,
        line_start=1,
        line_end=2,
        language="python",
        parent_name=None,
        params=None,
        return_type=None,
        is_test=False,
        file_hash="fixture",
        extra={},
    )


def _communities_fixture(store: GraphStore) -> None:
    """Two communities with members, so summaries have something to chew."""
    _node._store = store
    n1 = _node(1, "parse_token")
    n2 = _node(2, "parse_expr", file_path="src/parser.py")
    n3 = _node(3, "render_table", kind="Class", file_path="src/render.py")
    members = {
        1: [n1, n2],
        2: [n3],
    }
    comms = [
        {"id": 1, "name": "parser", "members": [n.qualified_name for n in members[1]], "size": 2, "cohesion": 0.9},
        {"id": 2, "name": "render", "members": [n.qualified_name for n in members[2]], "size": 1, "cohesion": 0.8},
    ]
    store_communities(store, comms)


def test_build_summaries_fills_orphan_table(tmp_path: Path) -> None:
    from code_review_graph.community_summaries import build_summaries

    store = _store(tmp_path)
    _communities_fixture(store)
    result = build_summaries(store)
    assert result["count"] == 2
    conn = sqlite3.connect(store.db_path)
    rows = conn.execute(
        "SELECT community_id, purpose FROM community_summaries ORDER BY community_id"
    ).fetchall()
    conn.close()
    assert len(rows) == 2
    assert all(purpose.strip() for _, purpose in rows)


def test_build_summaries_is_idempotent(tmp_path: Path) -> None:
    from code_review_graph.community_summaries import build_summaries

    store = _store(tmp_path)
    _communities_fixture(store)
    build_summaries(store)
    build_summaries(store)
    conn = sqlite3.connect(store.db_path)
    count = conn.execute("SELECT COUNT(*) FROM community_summaries").fetchone()[0]
    conn.close()
    assert count == 2


def test_extractive_provider_is_deterministic(tmp_path: Path) -> None:
    from code_review_graph.community_summaries import build_summaries

    store = _store(tmp_path)
    _communities_fixture(store)
    build_summaries(store)
    conn = sqlite3.connect(store.db_path)
    first = conn.execute(
        "SELECT purpose FROM community_summaries WHERE community_id = 1"
    ).fetchone()[0]
    conn.close()
    build_summaries(store)
    conn = sqlite3.connect(store.db_path)
    second = conn.execute(
        "SELECT purpose FROM community_summaries WHERE community_id = 1"
    ).fetchone()[0]
    conn.close()
    assert first == second


def test_cli_community_summary_prints(tmp_path: Path, capsys) -> None:
    from code_review_graph.community_summaries import build_summaries

    store = _store(tmp_path)
    _communities_fixture(store)
    build_summaries(store)
    from code_review_graph.cli import community_summary_text

    out = community_summary_text(store, community_id=1)
    assert "parser" in out
    assert "purpose" in out.lower() or len(out) > 20


def test_ask_local_ranks_communities(tmp_path: Path) -> None:
    from code_review_graph.community_summaries import ask_local, build_summaries

    store = _store(tmp_path)
    _communities_fixture(store)
    build_summaries(store)
    result = ask_local(store, "como funciona o parser de tokens?")
    assert result["mode"] == "local"
    assert result["communities"], "local ask deve ranquear ao menos uma comunidade"
    top = result["communities"][0]
    assert top["name"] == "parser"
    assert "summary" in top


def test_ask_global_outlines_every_community(tmp_path: Path) -> None:
    from code_review_graph.community_summaries import ask_global, build_summaries

    store = _store(tmp_path)
    _communities_fixture(store)
    build_summaries(store)
    result = ask_global(store)
    assert result["mode"] == "global"
    assert len(result["outline"]) == 2
    assert {"name", "summary", "size"} <= set(result["outline"][0])


def test_mcp_tool_community_ask_exists() -> None:
    from code_review_graph import main

    assert hasattr(main, "community_ask"), "tool MCP community_ask ausente"


def test_sinapse_warnings_report_igraph_and_staleness(tmp_path: Path) -> None:
    from code_review_graph.communities import IGRAPH_AVAILABLE
    from code_review_graph.community_summaries import build_summaries, sinapse_warnings

    store = _store(tmp_path)
    _communities_fixture(store)
    warnings = sinapse_warnings(store)
    # antes do build: a tabela existe (wrapper cria) e esta stale
    assert any("stale" in w.lower() for w in warnings)
    if not IGRAPH_AVAILABLE:
        assert any("igraph" in w.lower() or "leiden" in w.lower() for w in warnings)
    build_summaries(store)
    warnings_after = sinapse_warnings(store)
    assert not any("stale" in w.lower() for w in warnings_after)
