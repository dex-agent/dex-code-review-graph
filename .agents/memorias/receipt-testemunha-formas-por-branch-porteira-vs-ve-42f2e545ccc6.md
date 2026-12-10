---
implementation_version: v2
layer: L2
slug: receipt-testemunha-formas-por-branch-porteira-vs-ve-42f2e545ccc6
tags:
  - "#auto-memory/reference"
---

# receipt-testemunha-formas-por-branch-porteira-vs-verificador

Espelho da auto-memory do host ZCode (arquivo receipt-testemunha-formas-por-branch-porteira-vs-verificador.md, tipo reference).

Formas EXATAS do recibo dex.testemunha.v1 por ramo (medido 2026-12-08 no CRG): item SEM-PORTA no rol exige testemunha tipo=execucao (comando+saida_em+trecho da SAÍDA SALVA, não do SKILL.md); item COM-PORTA exige citacao com span do frontmatter (--- / name: / description:) + 2ª citação de uso; porteira do spt-kit lê PORTEIRA_VERIFICADOR para apontar o verificador real fora do workspace

Pago no CRG em 2026-12-08 (bloco 0011) com 4 bloqueios de hook medidos — as formas divergem POR RAMO e por quem lê (porteiro `--carregada` lê campos que o verificador não confere, e vice-versa):

- **Item SEM-PORTA no rol (ex.: chama-o-vigia)**: o porteiro `--carregada` (l. ~530 de porteiro-schema.py) exige testemunha `tipo: "execucao"` — `comando` + `saida_em` + trecho literal DA SAÍDA SALVA (linha do `--help` guardado, ≥20 chars). Duas citações do SKILL.md (mesmo com span do frontmatter) NÃO pagam: "recibo sem execucao da leitura".
- **Item COM-PORTA (ex.: dex-testemunha, tools-lixeira)**: exige `schema_lido_<pacote>` (citacao com trecho da porta + execucao do `--schema` com saída salva) E `skill_carregada_<slug>` (citacao com trecho da porta OU span do frontmatter do SKILL.md contendo `---` e `name:` + 2ª citação de uso conferida — `regra_span` exige DUAS conferidas, a 1ª com o span).
- **`regra_span` (verificar-recibo.py:217-241)**: 1ª citação = span contíguo do frontmatter (`---` + `name:`), 2ª = linha literal da seção de uso; menor que 20 chars normalizados reprova sempre (`MIN_CARACTERES`).
- **Porteira do spt-kit (S13, recibo `dex.repertorio.spt.v1`)**: vinculado ao sha256 dos BYTES do Trilho — editar o Trilho invalida o recibo; o desafio de linha é derivado do sha e pode cair em linha < 20 chars, e aí porteira (igualdade exata) × verificador (mínimo 20) ficam inconvergíveis — virou ISSUE-LOCAL-0060 no dex-PPIRTV. **Saída honesta enquanto o dono não cura:** `PORTEIRA_VERIFICADOR=<caminho do verificar-recibo.py real>` (porta documentada no próprio kit para a suíte).
- **Depois de pagar: o hook pode ainda reprovar** — ele delega ao porteiro `--carregada`, que lê campos que o verificador não confere. Ler o ramo `--carregada` do porteiro-schema.py (não o hook) para achar o campo exato.

**Por quê:** 4 bloqueios do chama-o-vigia na mesma sessão (ledger ADVINHOU-SCHEMA S2–S4) porque alternei entre as formas dos dois fiscais sem ler o ramo `--carregada` primeiro — o dono cobrou: engenheiro lê esquema, não lê a palma.

**Como aplicar:** ao pagar recibo para o hook PreToolUse, identificar o ramo do item (COM-PORTA via porta `.schm.md` / SEM-PORTA via triade do rol) ANTES de montar testemunhas; tipo `execucao` = trecho da saída salva; tipo `citacao` de SKILL.md = span do frontmatter na 1ª + linha de uso na 2ª.

**Emenda 2026-12-08 (noite):** o conflito porteira×verificador virou **ISSUE-LOCAL-0060 no dex-PPIRTV** (TRACKER do dono do spt-kit), com 3 curas propostas (porteira ignora testemunha exatamente igual ao desafio / verificador isenta trecho que é linha inteira da fonte / derivação só entre linhas ≥ 20 chars). O dono fixou a lei e o REGISTRY (sess_01f8e221) devolveu as citações do mentor fronteira que a sustentam: máquina cobra o TRAÇO ("the trace is the contract", arXiv 2605.20173v2 rowid 8), typed-contract tem deadline + retry budget (≤3) + política de resultado parcial, e o contrato se paga só quando o modo de falha evitado é caro (adivinhação paga pelo dono) — isento leitura barata (rowid 22, saga.html).

**Emenda 2026-12-08 (GO-PADRAO — 0060 CURADA na fonte, opção 3):** `linhaDesafio()` da porteira agora filtra para linhas com ≥ 20 caracteres aparados (`MINIMO_DESAFIO = 20`); sem linha elegível, desafio `null` → NAO MEDIDO honesto. Teste novo `spt-kit/tests/porteira-desafio.test.mjs` com 3 modos: propriedade (400 variantes de Trilho, nenhum desafio < 20), `--red` (detector — pré-fix reproduziu variante 2 derivando "## bd", 5 chars), `--degenerado` (índice sem linha elegível → null). Commit na dex-PPIRTV **pendente** do re-foto do CAPACITY (gate `CAPACITY_REEVALUATION_REQUIRED`: mudar script do spt-kit exige CAPACITY.md com seção `## Reavaliação` + CAPACITY.receipt.json com chave `reavaliacao_*` atualizados NO MESMO commit — precedentes: `reavaliacao_frente_f_porteira_0054_20261206`; suíte viva `npx vitest run` medida na janela). O desafio do Trilho CRG `71dfe17f` pós-fix passou a derivar linha elegível de 99 chars (linha_nao_vazia 45 de 78 elegíveis) — recibos antigos desse Trilho precisam do trecho da `consulta_toolsbook` atualizado para a nova linha derivada.

**Emenda 2026-12-08 (noite — dex-bootstrap e refinamentos do verificador):** (1) o molde do porteiro pode apontar `saida_em` para um caminho que não existe (`schema-dex-bootstrap-help.txt`) — gravar a saída da leitura no arquivo REAL que você salvou e apontar `saida_em` para ele; (2) o verificador CLI precisa de `--base skills=<registry>` sempre que houver testemunha com apelido `skills#` — sem a base, span válido vira `fonte_nao_resolvida` e o recibo inteiro reprova (o hook examina TODAS as testemunhas, não só as exigidas); (3) no ramo `--carregada` de pacote SEM-PORTA com tríade no rol, as testemunhas precisam ser tipo `execucao` (o porteiro rejeita `citacao` com "recibo sem execucao da leitura") e o `trecho` deve ser linha literal da SAÍDA SALVA; (4) `regra_span` exige DUAS citações conferidas para `skill_carregada` — o molde pode emitir só uma: acrescentar a 2ª (linha de uso) à mão; (5) a `fonte` do span precisa ser o arquivo que CONTÉM o span — para `skill_carregada`, SKILL.md (a porta `.schm.md` não tem `name:` e o span nunca casa).

**Emenda 2026-12-08 (fim de noite — a CAUSA-RAIZ do loop S2-S3 completada):** o porteiro `_verificar_carregada()` (l.1299-1301) exige `doc["conferido"]["veredito"] == "conferido"` no recibo, e o verificador `verificar()` (l.500-515) alimenta esse veredito com **TODAS** as `obrigacoes_span(doc)` — ignorando o `--exige`. Recibo único acumulado de vários blocos = spans velhos envenenam o veredito global para sempre; qualquer lapidação num SKILL.md citado defasa o trecho e quebra TODO recibo futuro. Sequência canônica que fecha em 1 rodada: `porteiro-schema.py --molde-cura <pacote> --recibo <recibo> --escrever` (inserção sancionada — edição ad hoc do recibo é 2º bloqueio ADVINHOU-SCHEMA) → leitura `--schema` salva em `saida_em` → trecho via Edit (nunca python) → `verificar-recibo.py <recibo> --exige <obrigacao> --base skills=~/.agents/skills --escrever` → conferir `conferido.veredito == "conferido"` → re-rodar o comando bloqueado. Detalhe: o porteiro interno HERDA `skills=~/.agents/skills` por default (`_bases_padrao()`, l.659) — só o CLI manual precisa do `--base`. A classe do aterro virou **ISSUE-LOCAL-0255 no tracker do registry** (com barata-scan vazio antes).

Relaciona: [[crg-issue-0011-identity-js-update-resolvido]], [[hash-em-git-bash-leitura-binaria-nao-sha256sum-cut]], [[registry-telefone-sessao-consulta-por-porta]], [[dex-ppirtv-0060-cura-porteira-pendente-commit]].

#auto-memory/reference

[Voltar às lembranças](../lembranca.md) [[lembranca|Lembranças]]

^receipt-testemunha-formas-por-branch-porteira-vs-ve-42f2e545ccc6-content
