---
implementation_version: v2
layer: L2
slug: dex-audio-motor-contrato-novo-20261121-981f13cd0954
tags:
  - "#auto-memory/reference"
---

# dex-audio-motor-contrato-novo-20261121

Espelho da auto-memory do host ZCode (arquivo dex-audio-motor-contrato-novo-20261121.md, tipo reference).

CONTRATO NOVO do áudio da casa (2026-11-21): a rota viva é dex-audio-motor (motor.py enviar --uso dex-pai --texto-arquivo + --idempotency-key, recibo JSON com message_id); a ponte antiga ~/.dex-agent/.../send-dex-agent-audio-summary.ps1 está SUPERSEDED — chamar o .ps1 morre sem JSON (pago 2x sem recibo até ler o SKILL.md)

A skill `dex-audio` mudou de contrato (vista em 2026-11-21): a rota viva é a skill irmã **`dex-audio-motor`**; a ponte antiga `~/.dex-agent/skills/dex-agent-audio-summary/scripts/send-dex-agent-audio-summary.ps1` está **SUPERSEDED** — chamá-la abre PowerShell e termina sem JSON nenhum (2 envios pagos sem recibo até ler a fonte — regra: 2 erros = PARE E LEIA O SKILL.md).

**Contrato certo**:
```bash
python -B "$USERPROFILE/.agents/skills/dex-audio-motor/scripts/motor.py" enviar \
  --uso dex-pai --texto-arquivo <resumo.txt> --idempotency-key <chave>
```
- Saída JSON com `ok`, `message_id` (recibo Telegram), `chat_id`, `motor_efetivo`, `voz_efetiva`, `fallback_usado` — EXIGIR `message_id`.
- Erros tipados: exit 1 contato não resolvido; 2 entrada inválida; 3 skill irmã ausente; 4 falha TTS/envio.
- Conferir contato antes: `motor.py resolver --uso dex-pai` (destino canônico vem da skill `dex-contatos`, loja `~/.dex-contatos`).
- CLI completa: `enviar/resolver/motores/selftest`, tríade `--help/--schema/--usage`; suíte `tests/test_motor.py`.
- **Ritmo medido (2026-12-08, msg 1858):** pauta de 2085 chars → 131,3 s de áudio (≈16 chars/s na FranciscaNeural). Alvo de 90 s = pauta de ~1400-1500 chars; duração maior NÃO é motivo para reenviar com chave nova (idempotência diverge = exit 2; um envio por chave).
- Dedupe por idempotency-key: repetir o mesmo comando devolve o recibo anterior sem novo envio (usar para CONFERIR entrega pendente, não para reenviar).

Modo áudio contínuo da burrinha (dono, reafirmado 2026-11-19): áudio apenas em avanço substancial/achado muito importante, tom gauchinha, texto normalizado, destino `--uso dex-pai`. Espelho napkin: `DEX-AUDIO-MOTOR-CONTRATO-NOVO` no napkin do CRG.

**Emenda do dono (2026-12-09, SUPERSEDE a voz da bruninha para fim de bloco):** a cada FINAL DE BLOCO com avanço substancial/achado importante/bloqueante, o áudio vai pela `/agent-audio` na **voz do CHATO** (`pt-BR-AntonioNeural`, tom firme/cético/direto dele, repertório gauchês do chato — NÃO o tom da bruninha-agulha), SEMPRE normalizado, resumo curto. Ritmo na AntonioNeural: medir no 1º envio (a régua de ~16 chars/s era da Francisca).

**Alerta vigente (09/12, medido 2×) — RESOLVIDO em 10/12:** o edge-TTS deu **429** em 2 envios seguidos (recibos 1874/1875, chaves gastas) e o fallback hardcoded caiu em kokoro/`pf_dora` (voz FEMININA) com o conteúdo entregue na voz errada. Em 10/12 o edge **voltou** (sonda verde): briefing 1905 saiu com `voz_efetiva = pt-BR-AntonioNeural`, `fallback_usado = false`, 102,3s — AntonioNeural medido ~12,7 chars/s nessa pauta. A cura do defeito de FUNDO segue aberta: **ISSUE-LOCAL-0259** no tracker do registry (fallback por infra perde a voz pedida sem recusar nem avisar; 4 curas candidatas incl. flag `--sem-fallback` e rota synthesize-only). Regra que fica: SEMPRE conferir `voz_efetiva` no recibo quando a voz é parte do produto; divergiu = DECLARAR no fechamento.

Relacionado: [[identidade-git-dex-agent-rewrite-20261121]]

#auto-memory/reference

[Voltar às lembranças](../lembranca.md) [[lembranca|Lembranças]]

^dex-audio-motor-contrato-novo-20261121-981f13cd0954-content
