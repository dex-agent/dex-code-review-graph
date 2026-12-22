"""Controle de atualização incremental (missão do dono 22/12).

Remove somente ``Gone`` de ``lib.ts`` sem tocar ``use.ts``: a atualização
incremental tem de produzir o MESMO conjunto de pares qualificados
(origem, tipo, destino) que um build limpo da mesma árvore em segundo
índice descartável — ``Mailer`` permanece, a relação para ``Gone``
desaparece. O hash do chamador é conferido idêntico entre as fases
(prova de que o incremental não reparsa o arquivo inalterado). Contagem
total de arestas ou hash SQLite não servem de substituto.
"""

import hashlib
from pathlib import Path

from code_review_graph.graph import GraphStore
from code_review_graph.incremental import full_build, incremental_update
from code_review_graph.postprocessing import run_post_processing


def _use_hash(root: Path) -> str:
    return hashlib.sha256((root / "use.ts").read_bytes()).hexdigest()


def _call_pairs(store: GraphStore, root: Path) -> set[tuple[str, str, str]]:
    prefix = root.resolve().as_posix() + "/"
    return {
        (
            e.source_qualified.removeprefix(prefix),
            e.kind,
            e.target_qualified.removeprefix(prefix),
        )
        for e in store.get_all_edges()
        if e.kind == "CALLS"
    }


def test_incremental_matches_clean_rebuild_after_export_removed(tmp_path, monkeypatch):
    monkeypatch.setenv("CRG_SERIAL_PARSE", "1")
    (tmp_path / ".git").mkdir()
    (tmp_path / "lib.ts").write_text(
        "export class Mailer {}\nexport class Gone {}\n", encoding="utf-8",
    )
    (tmp_path / "use.ts").write_text(
        'import * as lib from "./lib";\n'
        "export function f() { return [new lib.Mailer(), new lib.Gone()]; }\n",
        encoding="utf-8",
    )

    store = GraphStore(tmp_path / "graph.db")
    try:
        full_build(tmp_path, store)
        run_post_processing(store)
        pairs_before = _call_pairs(store, tmp_path)
        assert ("use.ts::f", "CALLS", "lib.ts::Mailer") in pairs_before
        assert ("use.ts::f", "CALLS", "lib.ts::Gone") in pairs_before
        hash_before = _use_hash(tmp_path)

        # remove SOMENTE Gone de lib.ts; use.ts intocado
        (tmp_path / "lib.ts").write_text(
            "export class Mailer {}\n", encoding="utf-8",
        )
        assert _use_hash(tmp_path) == hash_before, "use.ts não pode mudar"

        incremental_update(tmp_path, store, changed_files=["lib.ts"])
        run_post_processing(store)
        pairs_incremental = _call_pairs(store, tmp_path)

        rebuilt = GraphStore(tmp_path / "rebuilt.db")
        try:
            full_build(tmp_path, rebuilt)
            run_post_processing(rebuilt)
            pairs_clean = _call_pairs(rebuilt, tmp_path)
        finally:
            rebuilt.close()
    finally:
        store.close()

    assert pairs_incremental == pairs_clean, (
        "incremental divergiu do build limpo: "
        f"so-incremental={sorted(pairs_incremental)} limpo={sorted(pairs_clean)}"
    )
    assert ("use.ts::f", "CALLS", "lib.ts::Mailer") in pairs_clean
    assert ("use.ts::f", "CALLS", "lib.ts::Gone") not in pairs_clean
