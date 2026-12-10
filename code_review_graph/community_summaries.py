"""SINAPSE — semantic community summaries and local/global search (POC).

Fills the orphan ``community_summaries`` table (migration 15) with a
pluggable summary provider: the deterministic ``ExtractiveProvider`` is the
default (no LLM, house design); ``NIMSummaryProvider`` is the opt-in slot.
``ask_local``/``ask_global`` answer code-architecture questions from the
summaries the way GraphRAG's local/global search does (arXiv 2404.16130):
local = rank communities by question overlap; global = map-reduce outline.
"""

from __future__ import annotations

import json
from abc import ABC, abstractmethod
from collections import Counter
from typing import Any

from .communities import IGRAPH_AVAILABLE


class SummaryProvider(ABC):
    """Pluggable summary generator — mirrors EmbeddingProvider's ABC."""

    name: str = "base"

    @abstractmethod
    def summarize(self, community: dict[str, Any], members: list[dict[str, Any]]) -> str:
        """Return one deterministic summary paragraph for the community."""


class ExtractiveProvider(SummaryProvider):
    """Deterministic extractive summary — no LLM, no network, house default."""

    name = "extractive"

    def summarize(self, community: dict[str, Any], members: list[dict[str, Any]]) -> str:
        name = community.get("name", "?")
        cohesion = float(community.get("cohesion", 0.0))
        size = len(members) or int(community.get("size", 0))
        kinds = Counter(m.get("kind", "?") for m in members)
        kind_text = ", ".join(f"{kind} x{count}" for kind, count in kinds.most_common(3))
        symbols = sorted(m.get("name", "") for m in members if m.get("name"))
        top = ", ".join(symbols[:5])
        files = sorted({m.get("file_path", "") for m in members if m.get("file_path")})
        file_text = ", ".join(files[:3])
        return (
            f"Comunidade '{name}' com {size} símbolo(s) "
            f"(coesão {cohesion:.2f}; tipos: {kind_text or 'n/a'}). "
            f"Principais símbolos: {top or 'n/a'}. Arquivos: {file_text or 'n/a'}."
        )


class NIMSummaryProvider(SummaryProvider):
    """Opt-in LLM slot — NOT implemented in the POC (no network calls here).

    Exists so the provider seam is real: the next delta fills ``summarize``
    with a NIM/OpenRouter call using the house pool.
    """

    name = "nim"

    def summarize(self, community: dict[str, Any], members: list[dict[str, Any]]) -> str:
        raise NotImplementedError(
            "NIMSummaryProvider entra no proximo delta; use ExtractiveProvider"
        )


def _conn(store):
    return store._conn  # noqa: SLF001 — same seam store_communities uses


def _members_by_community(store) -> dict[int, list[dict[str, Any]]]:
    rows = _conn(store).execute(
        "SELECT id, community_id, kind, name, qualified_name, file_path "
        "FROM nodes WHERE community_id IS NOT NULL"
    ).fetchall()
    members: dict[int, list[dict[str, Any]]] = {}
    for node_id, community_id, kind, name, qn, file_path in rows:
        members.setdefault(int(community_id), []).append(
            {"id": node_id, "kind": kind, "name": name,
             "qualified_name": qn, "file_path": file_path}
        )
    return members


def _communities_rows(store) -> list[dict[str, Any]]:
    rows = _conn(store).execute(
        "SELECT id, name, cohesion, size FROM communities ORDER BY size DESC, id"
    ).fetchall()
    return [
        {"id": r[0], "name": r[1], "cohesion": r[2], "size": r[3]}
        for r in rows
    ]


def _summary_table_exists(store) -> bool:
    row = _conn(store).execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='community_summaries'"
    ).fetchone()
    return row is not None


def _ensure_summary_table(store) -> None:
    if not _summary_table_exists(store):
        _conn(store).execute(
            """
            CREATE TABLE IF NOT EXISTS community_summaries (
                community_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                purpose TEXT DEFAULT '',
                key_symbols TEXT DEFAULT '[]',
                risk TEXT DEFAULT 'unknown',
                size INTEGER DEFAULT 0,
                dominant_language TEXT DEFAULT '',
                FOREIGN KEY (community_id) REFERENCES communities(id)
            )
            """
        )
        _conn(store).commit()


def build_summaries(store, provider: SummaryProvider | None = None) -> dict[str, Any]:
    """Fill ``community_summaries`` for every stored community. Idempotent."""
    provider = provider or ExtractiveProvider()
    _ensure_summary_table(store)
    conn = _conn(store)
    communities = _communities_rows(store)
    members = _members_by_community(store)
    count = 0
    for community in communities:
        cid = community["id"]
        team = members.get(cid, [])
        purpose = provider.summarize(community, team)
        symbols = sorted(m["name"] for m in team if m.get("name"))
        languages = Counter(
            m.get("file_path", "").rsplit(".", 1)[-1] for m in team if m.get("file_path")
        )
        dominant = languages.most_common(1)[0][0] if languages else ""
        conn.execute(
            "INSERT OR REPLACE INTO community_summaries "
            "(community_id, name, purpose, key_symbols, risk, size, dominant_language) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (cid, community["name"], purpose, json.dumps(symbols),
             "unknown", len(team), dominant),
        )
        count += 1
    conn.commit()
    return {"count": count, "provider": provider.name}


def get_community_summaries(store) -> list[dict[str, Any]]:
    _ensure_summary_table(store)
    rows = _conn(store).execute(
        "SELECT community_id, name, purpose, key_symbols, risk, size, dominant_language "
        "FROM community_summaries ORDER BY size DESC, community_id"
    ).fetchall()
    return [
        {"community_id": r[0], "name": r[1], "purpose": r[2],
         "key_symbols": json.loads(r[3] or "[]"), "risk": r[4],
         "size": r[5], "dominant_language": r[6]}
        for r in rows
    ]


def community_summary_text(store, community_id: int) -> str:
    """CLI text for one community summary (command community-summary)."""
    for s in get_community_summaries(store):
        if s["community_id"] == community_id:
            return (
                f"Comunidade {s['community_id']}: {s['name']} "
                f"(tamanho {s['size']}, linguagem {s['dominant_language'] or 'n/a'})\n"
                f"purpose: {s['purpose']}\n"
                f"key_symbols: {', '.join(s['key_symbols'][:8]) or 'n/a'}\n"
                f"risk: {s['risk']}"
            )
    return f"comunidade {community_id} sem resumo — rode build_summaries primeiro"


def ask_local(store, question: str, limit: int = 3) -> dict[str, Any]:
    """GraphRAG local search: rank communities by question-term overlap."""
    summaries = get_community_summaries(store)
    members = _members_by_community(store)
    terms = [t for t in question.lower().replace("?", " ").split() if len(t) >= 3]
    ranked: list[dict[str, Any]] = []
    for s in summaries:
        haystack = " ".join(
            [s["name"], s["purpose"], *s["key_symbols"],
             *(m["name"] for m in members.get(s["community_id"], []))]
        ).lower()
        score = sum(1 for t in terms if t in haystack)
        if score:
            ranked.append({
                "community_id": s["community_id"], "name": s["name"],
                "summary": s["purpose"], "size": s["size"], "score": score,
            })
    ranked.sort(key=lambda r: (-r["score"], r["name"]))
    return {"mode": "local", "question": question, "communities": ranked[:limit]}


def ask_global(store) -> dict[str, Any]:
    """GraphRAG global search: map-reduce outline over all community summaries."""
    summaries = get_community_summaries(store)
    outline = [
        {"name": s["name"], "summary": s["purpose"], "size": s["size"],
         "community_id": s["community_id"]}
        for s in summaries
    ]
    outline.sort(key=lambda o: (-o["size"], o["name"]))
    return {"mode": "global", "outline": outline, "total": len(outline)}


def sinapse_warnings_conn(conn) -> list[str]:
    """Doctor warnings for the SINAPSE surfaces (igraph / summaries staleness)."""
    warnings: list[str] = []
    if not IGRAPH_AVAILABLE:
        row = conn.execute("SELECT COUNT(*) FROM communities").fetchone()
        if row and row[0]:
            warnings.append(
                "igraph ausente — comunidades directory-based (Leiden nao rodou); "
                "instale igraph para comunidades por coesao real"
            )
    row = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='community_summaries'"
    ).fetchone()
    if not row:
        warnings.append(
            "summaries stale: tabela community_summaries ausente — rode build_summaries"
        )
        return warnings
    total = conn.execute("SELECT COUNT(*) FROM communities").fetchone()[0]
    filled = conn.execute("SELECT COUNT(*) FROM community_summaries").fetchone()[0]
    if filled < total:
        warnings.append(
            f"summaries stale: {filled} resumos para {total} comunidades — rode build_summaries"
        )
    return warnings


def sinapse_warnings(store) -> list[str]:
    """Store-based wrapper for :func:`sinapse_warnings_conn`."""
    _ensure_summary_table(store)
    return sinapse_warnings_conn(_conn(store))


def ask_from_repo_root(repo_root: str, question: str, mode: str = "local",
                       limit: int = 3) -> dict[str, Any]:
    """Ask from a repo root: opens the graph, auto-builds summaries once."""
    from pathlib import Path
    from .graph import GraphStore
    from .incremental import get_data_dir

    data_dir = get_data_dir(Path(repo_root).expanduser().resolve())
    store = GraphStore(data_dir / "graph.db")
    if not get_community_summaries(store):
        build_summaries(store)
    if mode == "global":
        return ask_global(store)
    return ask_local(store, question, limit=limit)
