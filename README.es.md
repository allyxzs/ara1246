<p align="center"><img src="assets/demo.gif" alt="Demostración de ARA 1246" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1246" width="120"></p>

# ARA 1246 — Consultor de Proveedores

**Un termómetro de cuellos de botella de tus proveedores: retraso, defectos, coste, comunicación y dependencia, con causa probable y mejoras priorizadas — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1246/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1246 diagnostica cuellos de botella de proveedores a partir de seis números por proveedor (retraso medio en días, % de entregas retrasadas, % de artículos defectuosos, prima de precio vs mercado, tiempo de respuesta en horas y participación/dependencia). Cada una de las cinco dimensiones — retraso, defectos, coste, comunicación, dependencia — recibe un riesgo de 0 (sano) a 100 (peor), combinados en un riesgo general y una banda de severidad (bajo / atención / alto / crítico). Para cada proveedor señala los cuellos de botella sobre el límite, una causa probable (incluidas combinaciones como retrasos + respuestas lentas, o dependencia alta + precio sobre el mercado = cautividad) y mejoras priorizadas (P1/P2/P3 con horizonte en días y estimación de impacto), además de las principales acciones de toda la cartera.

- Panel oscuro premium en neón naranja claro: termómetros de cuello de botella clicables, cinco medidores verticales por dimensión, tarjeta de causa probable y acciones priorizadas
- Laboratorio qué-pasaría-si: arrastra los controles del proveedor seleccionado y vuelve a diagnosticar la cartera al instante
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión con proveedores ficticios

## Interfaz

![ARA 1246](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1246 demo
./bin/ara1246 demo --lang es        # también: --lang pt
./bin/ara1246 diagnose exemplo/fornecedores.json
./bin/ara1246 grafico assets/grafico.svg
./bin/ara1246 serve                 # http://127.0.0.1:12460
make check
```

## Demo determinista

```text
ARA 1246 — Consultor de Proveedores (demo, 2026-12-17)
- Prisma Componentes     riesgo  82.7 (crítico)  retraso 83 defectos 77 coste 72 comunicación 100 dependencia 90
  cuellos de botella: comunicación, dependencia, retraso, defectos, coste · causa probable: cause_combo_delay_comm · P1 act_delay_sla (14d); P1 act_delay_forecast (14d); P1 act_defect_8d (14d)
- Nordal Aços            riesgo  52.1 (alto)  retraso 41 defectos 35 coste 88 comunicación 32 dependencia 81
  cuellos de botella: coste, dependencia · causa probable: cause_combo_lockin · P1 act_cost_benchmark (14d); P1 act_cost_tender (14d); P1 act_dep_second (14d)
- Alba Logística         riesgo  13.9 (bajo)  retraso 21 defectos 5 coste 0 comunicación 4 dependencia 38
  cuellos de botella: ninguno · causa probable: cause_healthy · P3 act_monitor (90d)
6 proveedores · riesgo medio 44.5 · 1 críticos · más caliente: Prisma Componentes (82.7)
```

## Ejemplo de entrada

Mira [`exemplo/fornecedores.json`](exemplo/fornecedores.json) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión. Cada proveedor acepta `name`, `category`, `avg_delay_days`, `late_pct`, `defect_pct`, `price_premium_pct`, `response_hours` y `dependency_pct`.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1246","porta":12460}` |
| GET | `/api/demo` | diagnóstico de la demo determinista |
| POST | `/api/diagnose` | diagnostica `{"suppliers":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

Las pruebas cubren la puntuación, las bandas de severidad, las causas, las acciones priorizadas, los errores de validación, el gráfico determinista, la API local, los tres idiomas de la interfaz (mismas claves i18n en EN/PT/ES, selector visible, preferencia guardada) y los tres README enlazados.

## Privacidad

Funciona solo en `127.0.0.1:12460`, sin conexión, sin telemetría, sin CDN y sin nube. Los datos de tus proveedores nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Es un **diagnóstico orientativo** calculado desde los números que aportas, con pesos y límites fijos. **No** sustituye una auditoría o consultoría profesional ni una decisión contractual: confirma las causas probables con el proveedor y con tus registros antes de renegociar, penalizar o cambiar de fuente.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
