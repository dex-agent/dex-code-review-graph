"""Integração do dispatch CLI do comando ``ask`` (NameError da l.3573 curada).

Antes de ``492be507`` o dispatch chamava ``ask_from_repo_root(root, ...)`` com
``root`` indefinido no escopo — o comando ``ask`` inteiro quebrava com
``NameError``. Este teste atravessa o dispatch real (``main()`` importada),
não a função direta: com a cura revertida ele falha com NameError; com ela,
devolve JSON íntegro nos dois modos.
"""

import json
import subprocess
import sys
from pathlib import Path

LIB = "export class Mailer { send() {} }\n"
USE = 'import { Mailer } from "./lib";\nexport function f() { return new Mailer(); }\n'


def _cli(*args: str) -> tuple[int, str]:
    r = subprocess.run(
        [sys.executable, "-c",
         "from code_review_graph.cli import main; import sys; sys.argv=['crg']+sys.argv[1:]; main()",
         *args],
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180,
    )
    return r.returncode, r.stdout


def test_ask_dispatch_local_and_global(tmp_path):
    (tmp_path / ".git").mkdir()
    (tmp_path / "lib.ts").write_text(LIB, encoding="utf-8")
    (tmp_path / "use.ts").write_text(USE, encoding="utf-8")
    repo = str(tmp_path)

    rc, _ = _cli("build", "--repo", repo)
    assert rc == 0

    rc_local, out_local = _cli("ask", "--repo", repo, "como funciona o Mailer")
    assert rc_local == 0, out_local
    data = json.loads(out_local)
    assert data["mode"] == "local"
    assert data["communities"], "ask local sem comunidades no dispatch real"

    rc_global, out_global = _cli("ask", "--repo", repo, "arquitetura geral", "--mode", "global")
    assert rc_global == 0, out_global
    data = json.loads(out_global)
    assert data["mode"] == "global"
    assert data["outline"], "ask global sem outline no dispatch real"
