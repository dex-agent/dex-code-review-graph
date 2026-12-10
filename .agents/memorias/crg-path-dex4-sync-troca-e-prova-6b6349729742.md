---
implementation_version: v2
layer: L2
slug: crg-path-dex4-sync-troca-e-prova-6b6349729742
tags:
  - "#auto-memory/project"
---

# crg-path-dex4-sync-troca-e-prova

Espelho da auto-memory do host ZCode (arquivo crg-path-dex4-sync-troca-e-prova.md, tipo project).

Troca do PATH do CRG CONCLUÍDA (2026-11-24): PATH verificado em

O executável do PATH é um wheel congelado (`uv tool`); merge na `main` não o atualiza. Troca provada em 2026-11-23 (Trilho `2026-11-23-sync-path-dex4`, recibo `receipts/CRG-PATH-DEX4-20261123/`): bump nos 13 carimbos → wheel de `git archive` do HEAD → `uv tool install --force --offline -c constraints` → prova na cópia instalada → rollback ensaiado.

**Why:** sem o retrato de dependências, a 1ª instalação subiu `packaging` 26.3→26.4 em ferramenta compartilhada. E a primeira prova funcional "verde" rodou contra o CÓDIGO DO REPO: com o Python chamado da pasta do projeto, a pasta atual vence o `PYTHONPATH` — dei verde por motivo errado; o RED verdadeiro (3 falhas na dex.3) só apareceu com a origem conferida.

**How to apply:**
- Antes da troca: `uv pip list --python <tool>/Scripts/python.exe | sort > antes.txt`; gerar constraints (pular cabeçalho da tabela, pular a própria ferramenta) e instalar com `-c constraints.txt`; diff antes/depois deve mostrar só a linha da ferramenta.
- Prova na cópia instalada: `PYTHONPATH=<...>/Roaming/uv/tools/<tool>/Lib/site-packages python -P -B -c "import <pkg> as m; assert 'Roaming/uv/tools' in m.__file__"` e o pytest com `--rootdir`/`--confcutdir` fora do repo e `--import-mode=importlib`.
- Números de versão com `+` em regex são quantificador: `rg -q -F "2.4.0+dex.4"` (o `rg -q "..."` falso-negou o ER-04).
- Wheel com procedência: `git archive` do HEAD, comparar os 114 arquivos do pacote com o HEAD TIRANDO CRLF por LF (`core.autocrlf=true` transforma tudo; 106 iguais só com normalização, 0 diferentes de verdade, 7 gerados pelo hatchling).
- Suíte `packaging`: só passa em árvore limpa — da bancada o sdist leva `.venv-240dex` ( TRACKER 0012) e o run deixa `pip/cache` na raiz; `pytest ... | tail` esconde o exit — conferir `PIPESTATUS`.
- Grafos construídos antes de mudança de parser precisam de `build` completo (ISSUE-LOCAL-0011); `doctor` acusa o grafo atrasado.
- **Resultado (2026-11-24):** bloco fechado CONCLUIDO_COM_RESSALVAS. PATH verificado em `2.4.0+dex.4` por medida dupla (`--version` e `doctor` All good); bump `095c403f`, wheel `28a89653…`; CI success medido nos 4 heads (`4003ac7e`, `f0b0707c`, `83d51548` + fecho docs `34bad1f3` vigiado). `doctor` aceita commits docs-only à frente do grafo ("built at 095c403. HEAD is 34bad1f, but the graph already holds every file change") — não é problema. Rastro: TRACKER 0012 local (sdist leva resíduo local; suíte deixa `pip/cache` na raiz) e ISSUE-LOCAL-0067 no registry (skill cita dex.3/dex.1; `cli.py` idêntico entre dex.3 e dex.4). Grafos de OUTROS projetos precisam de `build` completo para enxergar `Effect.fn`.
- gatilho: CRG-TROCA-PATH-PROVA-COPIA-INSTALADA

Relaciona: [[hash-em-git-bash-leitura-binaria-nao-sha256sum-cut]], [[crg-versao-uma-fonte-gates-cegos-20261123]], [[espelho-auto-memory-mjs-ferramenta-canonica]].

#auto-memory/project

[Voltar às lembranças](../lembranca.md) [[lembranca|Lembranças]]

^crg-path-dex4-sync-troca-e-prova-6b6349729742-content
