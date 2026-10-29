# Auditoría de credibilidad — top 20 por tráfico

Generado: 2026-10-29 12:42 · GSC 90 días · contenido leído en vivo (REST)

## Resumen

- **3** piezas con hallazgo de credibilidad
- **15** con algún dato a confirmar
- **2** limpias

| # | Clics 90d | Pieza | Veredicto | Hallazgo principal |
|---|---|---|---|---|
| 1 | 8224 | `calculadora-de-prestaciones-laborales-en-republica-dominicana` | AMARILLO | 9 cifra(s) que no están en el archivo normativo (confirmar si son cálculos propios): ['RD$ |
| 2 | 3165 | `calculadora-de-vacaciones-en-republica-dominicana` | AMARILLO | 3 cifra(s) que no están en el archivo normativo (confirmar si son cálculos propios): ['RD$ |
| 3 | 2519 | `tabla-de-retencion-del-isr` | AMARILLO | 27 cifra(s) que no están en el archivo normativo (confirmar si son cálculos propios): ['50 |
| 4 | 1111 | `paso-a-paso-calculo-de-vacaciones` | AMARILLO | 5 cifra(s) que no están en el archivo normativo (confirmar si son cálculos propios): ['RD$ |
| 5 | 1025 | `prestaciones-laborales-por-renuncia` | ROJO | no cita ningún dominio oficial dominicano: la pieza no es verificable |
| 6 | 396 | `amnistia-fiscal` | AMARILLO | 8 cifra(s) que no están en el archivo normativo (confirmar si son cálculos propios): ['RD$ |
| 7 | 386 | `codigo-de-trabajo-dominicano-guia-para-contadores` | AMARILLO | el texto no menciona ningún año posterior a 2020: revisar si sigue vigente |
| 8 | 305 | `salario-minimo-en-republica-dominicana` | AMARILLO | 3 fecha(s) de años anteriores en el cuerpo (['1/junio/2025', '1/junio/2025', '1/junio/2025 |
| 9 | 300 | `reforma-al-codigo-tributario-ley-30-26` | AMARILLO | 12 cifra(s) que no están en el archivo normativo (confirmar si son cálculos propios): ['50 |
| 10 | 279 | `ganancia-de-capital-en-venta-de-inmuebles` | AMARILLO | 2 cifra(s) que no están en el archivo normativo (confirmar si son cálculos propios): ['RD$ |
| 11 | 278 | `salario-de-navidad-en-republica-dominicana` | ROJO | no cita ningún dominio oficial dominicano: la pieza no es verificable |
| 12 | 246 | `impuesto-sobre-sucesiones-y-donaciones-ley-30-26` | AMARILLO | 3 cifra(s) que no están en el archivo normativo (confirmar si son cálculos propios): ['RD$ |
| 13 | 245 | `recargos-por-mora-e-interes-indemnizatorio-dgii` | AMARILLO | 5 cifra(s) que no están en el archivo normativo (confirmar si son cálculos propios): ['36  |
| 14 | 243 | `calendario-de-pagos-a-la-tss` | VERDE | — |
| 15 | 239 | `como-se-calcula-la-bonificacion` | AMARILLO | 3 cifra(s) que no están en el archivo normativo (confirmar si son cálculos propios): ['RD$ |
| 16 | 236 | `que-es-la-cesantia-laboral` | VERDE | — |
| 17 | 194 | `retenciones-del-isr` | AMARILLO | 12 cifra(s) que no están en el archivo normativo (confirmar si son cálculos propios): ['2  |
| 18 | 179 | `formula-para-calcular-el-salario-diario` | ROJO | no cita ningún dominio oficial dominicano: la pieza no es verificable |
| 19 | 178 | `topes-cotizables-para-seguridad-social` | AMARILLO | 1 cifra(s) que no están en el archivo normativo (confirmar si son cálculos propios): ['12  |
| 20 | 174 | `preaviso-laboral-en-republica-dominicana` | AMARILLO | 6 cifra(s) que no están en el archivo normativo (confirmar si son cálculos propios): ['RD$ |

## Qué está verificado contra el acto (muestreo semántico)

Verificado contra Ley 30-26 (art. 7 y art. 8), Norma General 04-2026 de la DGII y Resolución CNS-01-2025:
- `recargos-por-mora-e-interes-indemnizatorio-dgii` → 3 % mensual, tope 100 %, contraste correcto con el esquema anterior (10 % + 4 %), pronto pago 90 %.
- `topes-cotizables-para-seguridad-social` → 232.230 / 464.460 / 92.892, consistentes con el salario mínimo de referencia de 23.223.
- `tabla-de-retencion-del-isr` → exención de 416.220 y tramos 15/20/25 %.
- `salario-minimo-en-republica-dominicana` → 29.988,00 / 27.489,60 / 18.421,20 / 16.993,20 (CNS-01-2025, desde 01-02-2026) y el ajuste de junio de 2026.

## Lo que hay que corregir, en orden

1. **Las tres piezas sin fuente oficial** (`prestaciones-laborales-por-renuncia`, `salario-de-navidad-en-republica-dominicana`, `formula-para-calcular-el-salario-diario`): citan el Código de Trabajo pero no enlazan el texto. Añadir la fuente oficial es lo que vuelve verificable el artículo.
2. **`salario-de-navidad`**: no menciona ningún año posterior a 2024. Los ejemplos pueden estar calculados con salarios viejos.
3. **Deuda de manual** (no es error): 6 a 10 puntos por pieza — `class` duplicado, sin procedimiento numerado, pocos H2 en las calculadoras.