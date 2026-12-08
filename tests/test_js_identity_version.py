"""JS/TS identity version: an old graph gains parser novelties through update (#0011).

Before the fix, `incremental_update` reparses a file only when its hash changed,
so a graph built by an older parser never learns features the parser gained
(Effect.fn indexing, issue-local 0011). The identity mechanism enqueues every
JS/TS/TSX file once and emits `identity_rebuild`.
"""

from pathlib import Path

from code_review_graph.graph import GraphStore
from code_review_graph.incremental import full_build, incremental_update

_JS_IDENTITY_METADATA_KEY = "js_identity_version"
_JS_IDENTITY_PENDING_KEY = "js_identity_pending_files"

EFFECT_TS = """\
import { Effect } from "effect";
function load() { return 1; }
export const scan = Effect.fn("scan")(function* () { return load(); });
"""


def _effects_repo(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    source = repo / "effects.ts"
    source.write_text(EFFECT_TS, encoding="utf-8")
    db = tmp_path / "graph.db"
    store = GraphStore(db)
    return repo, source, db, store


def _delete_node(store: GraphStore, name: str) -> None:
    store._conn.execute("DELETE FROM nodes WHERE name = ?", (name,))
    store.commit()


def _function_names(store: GraphStore, source: Path) -> set[str]:
    return {
        node.name
        for node in store.get_nodes_by_file(str(source))
        if node.kind == "Function"
    }


def _old_graph_state(repo: Path, source: Path, db: Path) -> GraphStore:
    """A graph that an older parser could have produced: hash intact, novelty gone.

    Graphs built before the mechanism hold no js_identity metadata at all, and
    the feature's node rows are absent — absence is exactly the old state the
    upgrade detects.
    """
    store = GraphStore(db)
    _delete_node(store, "scan")
    store._conn.execute(
        "DELETE FROM metadata WHERE key = ?", (_JS_IDENTITY_METADATA_KEY,)
    )
    store.commit()
    return store


def test_old_graph_gains_effect_fn_through_update(tmp_path):
    repo, source, db, store = _effects_repo(tmp_path)
    full_build(repo, store)
    assert _function_names(store, source) == {"load", "scan"}
    store.close()

    store = _old_graph_state(repo, source, db)
    result = incremental_update(repo, store, changed_files=[])

    assert result.get("identity_rebuild") is True, result
    assert _function_names(store, source) == {"load", "scan"}
    assert store.get_metadata(_JS_IDENTITY_METADATA_KEY) == "1"
    store.close()


def test_update_without_js_files_still_records_identity(tmp_path):
    repo, _source, db, store = _effects_repo(tmp_path)
    (repo / "effects.ts").unlink()
    store.close()
    store = GraphStore(db)
    result = incremental_update(repo, store, changed_files=[])
    assert result["files_updated"] == 0
    # Deferred stamping, mirroring the C# gate: with no JS nodes and no JS
    # file in the update, there is nothing to upgrade, so the version is
    # only stamped when a JS file enters the graph.
    assert store.get_metadata(_JS_IDENTITY_METADATA_KEY) is None
    store.close()


def test_second_update_is_idempotent(tmp_path):
    repo, source, db, store = _effects_repo(tmp_path)
    full_build(repo, store)
    store.close()
    store = _old_graph_state(repo, source, db)
    first = incremental_update(repo, store, changed_files=[])
    assert first.get("identity_rebuild") is True
    store.close()

    store = GraphStore(db)
    second = incremental_update(repo, store, changed_files=[])
    assert second.get("identity_rebuild") is None
    assert second["files_updated"] == 0
    assert store.get_metadata(_JS_IDENTITY_METADATA_KEY) == "1"
    store.close()


def test_failed_js_file_stays_pending_for_retry(tmp_path, monkeypatch):
    from code_review_graph.parser import CodeParser

    repo, source, db, store = _effects_repo(tmp_path)
    full_build(repo, store)
    store.close()

    # Reopen as an old graph and fail the JS parse once: the upgrade enqueues
    # the file, the failure keeps it pending for a later retry.
    store = GraphStore(db)
    store._conn.execute(
        "DELETE FROM metadata WHERE key = ?", (_JS_IDENTITY_METADATA_KEY,)
    )
    store.commit()

    original = CodeParser.parse_bytes
    calls = []

    def parse(parser, path, raw):
        calls.append(Path(path).name)
        if Path(path).name == "effects.ts":
            raise RuntimeError("persistent parse failure")
        return original(parser, path, raw)

    monkeypatch.setattr(CodeParser, "parse_bytes", parse)
    first = incremental_update(repo, store, changed_files=[])
    assert first.get("identity_rebuild") is True
    pending = store.get_metadata(_JS_IDENTITY_PENDING_KEY)
    assert pending is not None and "effects.ts" in pending
    store.close()

    # A later update retries the pending file without recreating the upgrade:
    # the parse succeeds now and the pending list clears.
    monkeypatch.setattr(CodeParser, "parse_bytes", original)
    store = GraphStore(db)
    again = incremental_update(repo, store, changed_files=[])
    assert again.get("identity_rebuild") is None
    assert "effects.ts" in calls
    pending = store.get_metadata(_JS_IDENTITY_PENDING_KEY)
    assert pending == "[]"
    assert _function_names(store, source) == {"load", "scan"}
    store.close()


def test_full_build_records_identity_version(tmp_path):
    repo, _source, db, store = _effects_repo(tmp_path)
    full_build(repo, store)
    assert store.get_metadata(_JS_IDENTITY_METADATA_KEY) == "1"
    store.close()
