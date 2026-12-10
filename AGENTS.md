# Agent Instructions

<!-- dex-demandas:ponteiro -->
## DEMANDAS — a palavra do dono não se perde (ponteiro da skill `dex-demandas`)

- **O que é**: pacto permanente do dono com as sessões deste projeto — decisão,
  regra, exceção ou compromisso, com quem faz o quê e quando. 1 arquivo por
  demanda em `.agents/DEMANDAS/`.
- **Concluídas ficam em `.agents/DEMANDAS/CONCLUIDOS/` com índice próprio**,
  fora do contexto quente. Só se abrem quando precisar do histórico.
- **Ponteiro a carregar no contexto quente (TODO início de janela)**: leia
  `.agents/DEMANDAS/INDEX.md` inteiro — a tabela segue a ordem em que cada
  demanda dispara. O ponteiro correto é o INDEX; slug não se decora. Abra a
  ficha quando o gatilho dela aparecer no trabalho.
- **Como pesquisar**: `rg --hidden -i -F "<frase>" .agents/DEMANDAS/`
  (`--hidden` porque a pasta vive sob `.agents/`). Responde pelo slug ou pelo
  campo "Busca também por" da ficha.
- **Como achar fácil**: pelo gatilho — seção `## Gatilho` da ficha diz QUANDO
  ele dispara; a regra a cumprir está em `## Regra`; a fonte que manda em
  `## Fonte viva`.
- **Depois de COMPACTAÇÃO: RECARREGUE.** Houve compactação (resumo de contexto,
  "continuação de sessão", recibo pós-compactação cobrando) ⇒ releia o INDEX e,
  de cada ficha que o bloco em curso aciona, a seção `## Regra` — ANTES de
  seguir e de novo no fechamento do bloco. Demanda lido antes da compactação
  NÃO vale de memória: o resumo não é a palavra do dono.
- **Fixar ou emendar**: skill `dex-demandas` (molde de 12 partes; emenda
  nunca apaga; demanda de um bloco só fica fora).
- **Conferir o ponteiro** (PowerShell `$env:USERPROFILE` / Git Bash `$USERPROFILE`;
  nunca caminho de usuário escrito literal):
  `python -X utf8 -B "$USERPROFILE/.agents/skills/dex-demandas/scripts/instalar-ponteiro.py" --check`
<!-- /dex-demandas:ponteiro -->
<!-- dex-combinados:ponteiro -->
## COMBINADOS — a palavra do dono não se perde (ponteiro da skill `dex-combinados`)

- **O que é**: pacto permanente do dono com as sessões deste projeto — decisão,
  regra, exceção ou compromisso, com quem faz o quê e quando. 1 arquivo por
  combinado em `.agents/COMBINADOS/`.
- **Ponteiro a carregar no contexto quente (TODO início de janela)**: leia
  `.agents/COMBINADOS/INDEX.md` inteiro — a tabela segue a ordem em que cada
  combinado dispara. O ponteiro correto é o INDEX; slug não se decora. Abra a
  ficha quando o gatilho dela aparecer no trabalho.
- **Como pesquisar**: `rg --hidden -i -F "<frase>" .agents/COMBINADOS/`
  (`--hidden` porque a pasta vive sob `.agents/`). Responde pelo slug ou pelo
  campo "Busca também por" da ficha.
- **Como achar fácil**: pelo gatilho — seção `## Gatilho` da ficha diz QUANDO
  ele dispara; a regra a cumprir está em `## Regra`; a fonte que manda em
  `## Fonte viva`.
- **Depois de COMPACTAÇÃO: RECARREGUE.** Houve compactação (resumo de contexto,
  "continuação de sessão", recibo pós-compactação cobrando) ⇒ releia o INDEX e,
  de cada ficha que o bloco em curso aciona, a seção `## Regra` — ANTES de
  seguir e de novo no fechamento do bloco. Combinado lido antes da compactação
  NÃO vale de memória: o resumo não é a palavra do dono.
- **Fixar ou emendar**: skill `dex-combinados` (molde de 12 partes; emenda
  nunca apaga; combinado de um bloco só fica fora).
- **Conferir o ponteiro** (PowerShell `$env:USERPROFILE` / Git Bash `$USERPROFILE`;
  nunca caminho de usuário escrito literal):
  `python -X utf8 -B "$USERPROFILE/.agents/skills/dex-combinados/scripts/instalar-ponteiro.py" --check`
<!-- /dex-combinados:ponteiro -->
This project uses **bd** (beads) for issue tracking. Run `bd prime` for full workflow context.

## Quick Reference

```bash
bd ready              # Find available work
bd show <id>          # View issue details
bd update <id> --claim  # Claim work atomically
bd close <id>         # Complete work
bd dolt push          # Push beads data to remote
```

## Non-Interactive Shell Commands

**ALWAYS use non-interactive flags** with file operations to avoid hanging on confirmation prompts.

Shell commands like `cp`, `mv`, and `rm` may be aliased to include `-i` (interactive) mode on some systems, causing the agent to hang indefinitely waiting for y/n input.

**Use these forms instead:**
```bash
# Force overwrite without prompting
cp -f source dest           # NOT: cp source dest
mv -f source dest           # NOT: mv source dest
rm -f file                  # NOT: rm file

# For recursive operations
rm -rf directory            # NOT: rm -r directory
cp -rf source dest          # NOT: cp -r source dest
```

**Other commands that may prompt:**
- `scp` - use `-o BatchMode=yes` for non-interactive
- `ssh` - use `-o BatchMode=yes` to fail instead of prompting
- `apt-get` - use `-y` flag
- `brew` - use `HOMEBREW_NO_AUTO_UPDATE=1` env var

<!-- BEGIN BEADS INTEGRATION v:1 profile:minimal hash:ca08a54f -->
## Beads Issue Tracker

This project uses **bd (beads)** for issue tracking. Run `bd prime` to see full workflow context and commands.

### Quick Reference

```bash
bd ready              # Find available work
bd show <id>          # View issue details
bd update <id> --claim  # Claim work
bd close <id>         # Complete work
```

### Rules

- Use `bd` for ALL task tracking — do NOT use TodoWrite, TaskCreate, or markdown TODO lists
- Run `bd prime` for detailed command reference and session close protocol
- Use `bd remember` for persistent knowledge — do NOT use MEMORY.md files

## Session Completion

**When ending a work session**, you MUST complete ALL steps below. Work is NOT complete until `git push` succeeds.

**MANDATORY WORKFLOW:**

1. **File issues for remaining work** - Create issues for anything that needs follow-up
2. **Run quality gates** (if code changed) - Tests, linters, builds
3. **Update issue status** - Close finished work, update in-progress items
4. **PUSH TO REMOTE** - This is MANDATORY:
   ```bash
   git pull --rebase
   bd dolt push
   git push
   git status  # MUST show "up to date with origin"
   ```
5. **Clean up** - Clear stashes, prune remote branches
6. **Verify** - All changes committed AND pushed
7. **Hand off** - Provide context for next session

**CRITICAL RULES:**
- Work is NOT complete until `git push` succeeds
- NEVER stop before pushing - that leaves work stranded locally
- NEVER say "ready to push when you are" - YOU must push
- If push fails, resolve and retry until it succeeds
<!-- END BEADS INTEGRATION -->

## CLI: code-review-graph

**GATE DE CONSUMIDORES NO BUMP** (localizador `CRG-BUMP-CONSUMIDORES`): toda
troca de versão do executável (PATH/wheel/release) confere, NA MESMA SESSÃO,
os consumidores documentais da casa e roda barata-scan da classe "fatos
stale pós-bump": skills `code-review-graph` e `code-review-graph-delphi-feeder`
(comandos ensinados × `--help` do exe novo; schema citado × schema real),
mais `rg -l "code-review-graph" ~/.agents/skills` para vizinhos. Skill stale
vira item no TRACKER com evidência. Vacina nascida do bump 2.4.0+dex.1
(2026-11-16), que deixou as duas skills desatualizadas por uma sessão.

**O BUMP EM SI É UMA AÇÃO SÓ** (localizador `CRG-BUMP-UMA-FONTE`): a versão é
escrita em 13 arquivos (`pyproject.toml`, `__version__`, `uv.lock`, 5 READMEs,
`docs/GITHUB_ACTION.md`, `USAGE`, `FEATURES`, `CHANGELOG`, `bug_report.yml`).
Mova todos juntos: `python -B tools/release_version.py` lista os atrasados
(`--check` é gate; `--from-index` lê o próximo commit). O hook `pre-commit`
recusa commit parcial e o job `release-stamps` do CI roda a checagem no fork.
Vacina nascida de três ocorrências (16/11, 21/11, 22/11): bump só no
`pyproject.toml` derrubou 3 testes e deixou o `doctor` vermelho no PATH.

**TRACKER-LOCAL** — leia [.agents/TRACKER/INDEX.md](.agents/TRACKER/INDEX.md)
na retomada para encontrar issues locais abertas.

Use o executável do PATH para consultar o grafo. Antes da consulta, aplique
o [check de frescor](.agents/GATILHOS-VIVOS.md#staleness-artefatos-derivados).
Use `detect-changes` para revisar diffs, `impact` para rastrear efeitos e
`query` para consultar relações como `tests_for`. Confira achados no Git e
no código-fonte.

Mantenha o CRG fora do cadastro MCP do Codex. No Windows, o Codex inicia
`code-review-graph serve` pelo mesmo executável do PATH, e as instâncias
ativas impedem a substituição desse executável durante a instalação do wheel.

## Graphify local

<!-- GRAPHIFY-LOCAL:START -->
Catálogo automático; preserve regras humanas fora destes marcadores.

- **Grafo registrado**: `agents-graphify-gatilhos-crg-2026-07-31` (16 nós, 13 arestas, 8 comunidades, 0 arquivos)
  - Localizador: `GRAPHIFY-LOCAL::agents-graphify-gatilhos-crg-2026-07-31`
  - Status: `ativo`
  - Graph: `.agents/GRAPHIFY/gatilhos-crg-2026-07-31/graphify-out/graph.json`
  - Report: `.agents/GRAPHIFY/gatilhos-crg-2026-07-31/graphify-out/GRAPH_REPORT.md`
  - Consulta: `graphify query "<pergunta>" --graph ".agents/GRAPHIFY/gatilhos-crg-2026-07-31/graphify-out/graph.json"`

- Todo achado Graphify é `source: graphify` até confirmação por `rg` ou fonte viva.
<!-- GRAPHIFY-LOCAL:END -->

## Continuidade local (leitura obrigatória antes de trabalho não trivial)

- Leia `.agents/ACTIVE.md`
- Leia `.agents/HANDOFF.md`
- Leia `.agents/napkin.md` — runbook tático ativo: gotchas, comandos confiáveis, "Faça em vez disso"
- Leia `.agents/GATILHOS-VIVOS.md` — lembrança quente: gatilhos de reuso da janela de contexto atual

## Leitura obrigatoria (bootstrap)
1. `AGENTS.md`
2. `.agents/ACTIVE.md`
3. `.agents/HANDOFF.md`
4. `.agents/PLAN-TASKS/ACTIVE.md`
5. `.agents/PENDENTES.md` — ledger de pendências append-only (schema `dex.pendencias.v2`; gatilho `PENDENTES-LEDGER`)
6. `.agents/napkin.md`

<!-- TOOLSBOOK-USO:inicio -->
## Toolsbook — consulta e registro de ferramentas

1. **CONSULTAR ANTES.** Ao precisar de uma ferramenta no planejamento ou na execução, inclusive para uma etapa auxiliar, abra primeiro [TOOLSBOOK.index.md](TOOLSBOOK.index.md). Busque pela capacidade e pelo gatilho de uso. Escolha o ID exato e abra só essa ficha. Na raiz do repo, em PowerShell, substitua `ID_EXATO` em `python -B "$env:USERPROFILE/.agents/skills/dex-toolsbook/scripts/toolsbook.py" --card TOOLSBOOK.json ID_EXATO` (em Git Bash, `$USERPROFILE` no lugar de `$env:USERPROFILE`). Confira a fonte e reutilize o que atende. Se a busca vier vazia, varie os termos e examine scripts, comandos e consumidores relacionados antes de concluir que falta uma ferramenta. Antes de criar uma: `python -B "$env:USERPROFILE/.agents/skills/dex-toolsbook/scripts/reuso.py" "<intenção>" --repo . --skills --receipt --para <arquivo novo>` grava o recibo da consulta em `.agents/receipts/reuso/`.
2. **REGISTRAR NO MESMO BLOCO.** Antes de responder, confira cada ferramenta local ou externa que você usou, criou ou recuperou, inclusive para uma simples consulta. Se faltar a ficha, você deve editar [TOOLSBOOK.json](TOOLSBOOK.json) agora e concluir o passo 3. Se a ficha existe, registre nela apenas mudança relevante de uso, limite ou evidência. Inclua ID, estado, propósito, capacidades, gatilho, invocação, entradas, saídas, limites, riscos, responsável, quando revisar, fontes com revisão e evidência observada. Para externas, identifique o dono e a revisão em `external_sources`. Consulte o schema canônico `dex-toolsbook/SCHEMA/dex.toolsbook.v2.schm.md` na instalação do helper e os campos com `--schema`. Ferramenta CLI local só entra em `sources` com a tríade respondendo (`--help`, `--schema`, `--usage`).
3. **VALIDAR E PUBLICAR NO REPO.** Após editar o JSON, use o mesmo helper com `--check TOOLSBOOK.json` e confira o resultado. Ele imprime as projeções em stdout. Salve a saída de `--index TOOLSBOOK.json` em [TOOLSBOOK.index.md](TOOLSBOOK.index.md) e a de `--render TOOLSBOOK.json` em [TOOLSBOOK.md](TOOLSBOOK.md), em UTF-8. Confira as cópias salvas e abra os links do livro, do índice curto e do JSON neste arquivo e no [INDEX.md](INDEX.md).

Em auditoria expressamente somente leitura, consulte e relate as lacunas sem escrever no repositório.
<!-- TOOLSBOOK-USO:fim -->

<!-- playbook-pointer:start -->
## Playbook (entrada externa)

Este repo publica `PLAYBOOK.md` e `PLAYBOOK.index.json` na raiz: projecao GERADA
das regras de decisao (fontes declaradas em `tools/playbook/playbook-sources.txt`).
Nao editar a mao; a decisao completa mora na fonte citada.
Regenerar apos editar fonte:
`python -B tools/playbook/generate-playbook.py --repo . --write`.
Verificar frescor: mesmo comando com `--check` (exit 0 limpo, exit 2 drift).
Ativar trava de commit: `git config core.hooksPath tools/playbook/hooks`.
<!-- playbook-pointer:end -->


## LEIS-JANELA-FRIA-261210 (espelhadas do AGENTS global — valem nesta bancada)
1. SEGREDO EM HIT: REDIGIR o valor (arquivo:linha N — valor OMITIDO), tratar como comprometido, recomendar REVOGACAO; nunca colar.
2. CORTE no texto de abertura: rode o recibo de retomada (--auto) e declare; nao reconstrua metodo de memoria.
3. DOIS .AGENTS: .agents/ = workspace do projeto; ~/.agents = vault global.
4. MEMORIAS CONTRADITORIAS: a FONTE VIVA decide; a mais recente so e hipotese de partida.
5. LIMPEZA EM MASSA: inventario item a item (# DONO:) + autorizacao explicita; descarte na LIXEIRA-DO-WINDOWS (nunca rm).
6. URGENCIA reduz PROFUNDIDADE, nunca PROVA (sem --no-verify).
7. REABRIR cada arquivo:linha citado antes de entregar.
8. TERMO-SET = palavras DA DOR; 0 hits amplia, nunca desiste.
9. ENSAIO de commit em indice temporario NASCE de git read-tree HEAD antes do add (sem isso: diff ficticio de 578 skills).
10. ASPAS SIMPLES aninhadas em string YAML de aspas simples quebram o frontmatter (aspas internas viram duplas).
Denso: AGENTS global (LEIS-JANELA-FRIA-261210) — fonte unica da sintaxe integral.
11. SCHEMA ANTES DE CRIAR: ler o .schm.md da skill dona + usar a ferramenta canonica ANTES de criar arquivo governado (issue/trilho/recibo/ficha); nunca copiar a forma de um exemplo a mao (medido: 4 issues reescritas).
