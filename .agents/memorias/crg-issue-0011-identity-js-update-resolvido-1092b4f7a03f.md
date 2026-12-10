---
implementation_version: v2
layer: L2
slug: crg-issue-0011-identity-js-update-resolvido-1092b4f7a03f
tags:
  - "#auto-memory/project"
---

# crg-issue-0011-identity-js-update-resolvido

Espelho da auto-memory do host ZCode (arquivo crg-issue-0011-identity-js-update-resolvido.md, tipo project).

ISSUE-LOCAL-0011 do CRG CURADA (2026-12-08, commit 7a21f8bf): js_identity_version=\"1\" reenfileira JS/TS/TSX no update quando a metadata diverge — grafo velho ganha feature nova de parser pelo update; RED→GREEN provado, doctor avisa sem vermelho; 3 armadilhas medidas na implementação (fixture sem import de effect, failed fora do escopo, lixo sintático não é falha de parse)

ISSUE-LOCAL-0011 (P2) curada na causa em 2026-12-08, commit `7a21f8bf` (trilho commitado em `1a34b677`): `js_identity_version="1"` espelha o mecanismo `nested_scope_identity_version` (mais recente que `csharp_upgrade`) — quando a metadata diverge, JS/TS/TSX reenfileirados uma vez, resultado com `identity_rebuild`, falhas retidas em `js_identity_pending_files` para retry, `full_build` grava a versão, `doctor` AVISA sem vermelho (aviso entra no próximo bump; wheel dex.4 do PATH não tem).

**Três armadilhas medidas na implementação (RED→GREEN real):**
1. **Fixture sem o import não dispara a feature** — `Effect.fn` só é indexado quando o arquivo importa o binding de `"effect"` (`import_map` em parser.py:15076: `_js_effect_fn_body` só é tentado se `import_map` não vazio). Fixture honesta: `import { Effect } from "effect";` + uma linha de `export const scan = ...`.
2. **`failed` definido dentro de um bloco condicional paralelo** — espelhar um mecanismo que define `failed = {...}` dentro do próprio `if` dá `UnboundLocalError` no bloco irmão; cura: computar no escopo comum antes dos três blocos (R15 chokepoint).
3. **Lixo sintático NÃO é falha de parse** — tree-sitter é tolerante: "this is not valid typescript +++" parseia (só nó File, sem erro). Para provar a pendência de retry, usar `failing_parser` com monkeypatch que levanta (técnica de `tests/test_identity_retry.py`), e LEMBRAR de relaxar o monkeypatch antes do retry (senão o 2º update falha igual e a pendência se retém — comportamento correto do mecanismo, teste é que não relaxou).

**Prova:** RED 5 falhas antes do fix; GREEN 5 passed depois; suíte do bloco 254 passed; vizinho `test_csharp_namespaces` com 48 falhas IGUAIS com e sem o fix (stash-teste com controle = dívida pré-existente, não regressão). Fiscal de fechamento: exit 0, vermelho 0.

**Para fechar o issue:** marcar fechado no TRACKER só após CI verde do HEAD; registrar como irmãos da classe vue/svelte (sem identidade, agrupados com JS em change_details.py) e o aviso de `watch` que só dispara rebuild com `files_updated > 0` (relato do desenhista, não verificado).

**FECHADO (2026-12-08 fim do bloco):** CI do `84d62e0b` **success**; 0011 marcado FECHADO no TRACKER do CRG (disco — TRACKER não é versionado neste repo) com a prova; ACTIVE/INDEX marcados (commit `4b7e6c66`). **Lição do caminho:** o CI pegou `I001` (import local desordenado no doctor.py) porque o **ruff sumiu da venv local** — lint só existia no CI; cura `84d62e0b` (ruff `--fix` + ruff reinstalado na venv). Lição de classe: runs intermediários vermelhos por lint herdado são esperados — conferir que os 18 jobs de TESTE passaram antes de acusar a cura (todos passaram).

**Consulta do REGISTRY consumida (08/12, sess_01f8e221, integrada no HANDOFF via commit ac209e64):** oraculo-clean-code (FTS5 build sha256-e1eeb551) CONFIRMA a cura aplicada — rowid 122 "Vertical Distance" (Clean Code EN 2008): variável compartilhada nasce no topo do escopo comum do orquestrador, nunca dentro de um ramo; rowids 52/71 sustentam o REFINAMENTO seguinte (candidato R7, não deste bloco): extrair cada upgrade (csharp/nested/js) para função pequena que RETORNA seu failed_set, o orquestrador junta os conjuntos — estado compartilhado nunca cruza por escopo de bloco vizinho. Mentor fronteira-estocastico-deterministica (build e2a1d6f3) validou o desenho da cobrança do porteiro: typed-contract com deadline e RETRY BUDGET (≤3 da casa), máquina cobra o TRAÇO ("the trace is the contract"), contrato se paga quando o modo de falha evitado é caro (adivinhação paga pelo dono) e isenta leitura barata.

Relaciona: [[crg-path-dex4-sync-troca-e-prova]] (prova na cópia instalada), [[crg-pr6-effect-fn-revisao-20261123]] (a feature que motivou o 0011), [[registry-telefone-sessao-consulta-por-porta]] (quem executou as consultas).

#auto-memory/project

[Voltar às lembranças](../lembranca.md) [[lembranca|Lembranças]]

^crg-issue-0011-identity-js-update-resolvido-1092b4f7a03f-content
