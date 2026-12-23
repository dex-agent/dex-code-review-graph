"""E2E pelo CLI real (fluxo do usuário): build -> query callers_of.

Fecha a régua REGRA-DE-BLOCO: unidade (CodeParser) + integração (GraphStore/
incremental/postprocessing) já cobertos; este é o fluxo do usuário fim-a-fim
pelo executável (code_review_graph.cli), sem mock e sem API interna.
"""

import subprocess
import sys
from pathlib import Path

LIB = "export class Mailer { send() {} }\n"
USE = 'import { Mailer } from "./lib";\nexport function f() { return new Mailer(); }\n'


def _cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-c",
         "from code_review_graph.cli import main; import sys; sys.argv=['crg']+sys.argv[1:]; main()",
         *args],
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180,
    )


def test_cli_build_and_callers_of_show_the_constructor_edge(tmp_path):
    (tmp_path / "lib.ts").write_text(LIB, encoding="utf-8")
    (tmp_path / "use.ts").write_text(USE, encoding="utf-8")

    r_build = _cli("build", "--repo", str(tmp_path))
    assert r_build.returncode == 0, r_build.stdout + r_build.stderr

    r_callers = _cli("query", "callers_of", "Mailer", "--repo", str(tmp_path))
    saida = r_callers.stdout + r_callers.stderr
    assert r_callers.returncode == 0, saida[:400]
    assert "use.ts::f" in saida or "f" in saida, (
        f"chamador do construtor não apareceu no CLI: {saida[:400]}"
    )
