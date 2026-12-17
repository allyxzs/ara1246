<p align="center"><img src="assets/demo.gif" alt="Demonstração do ARA 1246" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1246" width="120"></p>

# ARA 1246 — Consultor de Fornecedores

**Um termômetro de gargalos dos seus fornecedores: atraso, defeitos, custo, comunicação e dependência, com causa provável e melhorias priorizadas — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1246/actions/workflows/ci.yml/badge.svg)

> ARA 1246 · Consultor de Fornecedores — diagnostica gargalos e sugere melhorias em fornecedores (família ARA 12xx)

## O que faz

O ARA 1246 diagnostica gargalos de fornecedores a partir de seis números por fornecedor (atraso médio em dias, % de entregas atrasadas, % de itens defeituosos, prêmio de preço vs mercado, tempo de resposta em horas e participação/dependência). Cada uma das cinco dimensões — atraso, defeitos, custo, comunicação, dependência — recebe um risco de 0 (saudável) a 100 (pior), combinados num risco geral e numa faixa de severidade (baixo / atenção / alto / crítico). Para cada fornecedor, ele aponta os gargalos acima do limite, uma causa provável (incluindo combinações como atrasos + respostas lentas, ou dependência alta + preço acima do mercado = aprisionamento) e melhorias priorizadas (P1/P2/P3 com horizonte em dias e estimativa de impacto), além das principais ações da carteira inteira.

- Dashboard escuro premium em neon laranja claro: termômetros de gargalo clicáveis, cinco medidores verticais por dimensão, cartão de causa provável e ações priorizadas
- Laboratório e-se: arraste os controles do fornecedor selecionado e rediagnostique a carteira na hora
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline com fornecedores fictícios

## Interface

![ARA 1246](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1246 demo
./bin/ara1246 demo --lang pt        # também: --lang es
./bin/ara1246 diagnose exemplo/fornecedores.json
./bin/ara1246 grafico assets/grafico.svg
./bin/ara1246 serve                 # http://127.0.0.1:12460
make check
```

## Demo determinística

```text
ARA 1246 — Consultor de Fornecedores (demo, 2026-12-17)
- Prisma Componentes     risco  82.7 (crítico)  atraso 83 defeitos 77 custo 72 comunicação 100 dependência 90
  gargalos: comunicação, dependência, atraso, defeitos, custo · causa provável: cause_combo_delay_comm · P1 act_delay_sla (14d); P1 act_delay_forecast (14d); P1 act_defect_8d (14d)
- Nordal Aços            risco  52.1 (alto)  atraso 41 defeitos 35 custo 88 comunicação 32 dependência 81
  gargalos: custo, dependência · causa provável: cause_combo_lockin · P1 act_cost_benchmark (14d); P1 act_cost_tender (14d); P1 act_dep_second (14d)
- Alba Logística         risco  13.9 (baixo)  atraso 21 defeitos 5 custo 0 comunicação 4 dependência 38
  gargalos: nenhum · causa provável: cause_healthy · P3 act_monitor (90d)
6 fornecedores · risco médio 44.5 · 1 críticos · mais quente: Prisma Componentes (82.7)
```

## Exemplo de entrada

Veja [`exemplo/fornecedores.json`](exemplo/fornecedores.json) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline. Cada fornecedor aceita `name`, `category`, `avg_delay_days`, `late_pct`, `defect_pct`, `price_premium_pct`, `response_hours` e `dependency_pct`.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1246","porta":12460}` |
| GET | `/api/demo` | diagnóstico da demo determinística |
| POST | `/api/diagnose` | diagnostica `{"suppliers":[...]}` |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

Os testes cobrem a pontuação, as faixas de severidade, as causas, as ações priorizadas, os erros de validação, o gráfico determinístico, a API local, os três idiomas da interface (mesmas chaves i18n em EN/PT/ES, seletor visível, preferência salva) e os três READMEs linkados.

## Privacidade

Roda só em `127.0.0.1:12460`, offline, sem telemetria, sem CDN e sem nuvem. Os dados dos seus fornecedores nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

É um **diagnóstico orientativo** calculado dos números que você fornece, com pesos e limites fixos. **Não** substitui auditoria ou consultoria profissional nem decisão contratual: confirme as causas prováveis com o fornecedor e com os seus registros antes de renegociar, penalizar ou trocar de fonte.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
