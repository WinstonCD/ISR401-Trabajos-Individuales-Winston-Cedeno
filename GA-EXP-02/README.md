# GA-EXP-02 — Informe de coevaluación de exposiciones

**Asignatura:** Ingeniería de Requerimientos (ISR-401)  
**Actividad:** GA-EXP-02 — Informe de la coevaluación de la exposición de sus compañeros  
**Exposición observada:** GA-SUM-02 (EXP-1)  
**Evaluador:** Cedeño Avila Winston Damian  
**Equipo del evaluador:** Equipo #3 Jira y ChatGPT, CNVR  
**Fecha:** 2 de diciembre de 2026

## Estructura final

```text
GA-EXP-02/
├── README.md
├── main.tex
├── main.pdf
├── referencias.bib
├── evidencias/
│   ├── README.md
│   ├── observaciones-grupo-01-APS.txt
│   ├── observaciones-grupo-02-CMR.txt
│   └── observaciones-grupo-04-GR.txt
├── informes/
│   ├── grupo-01-APS.tex
│   ├── grupo-02-CMR.tex
│   └── grupo-04-GR.tex
└── informe/
    └── .gitkeep
```

Se evalúan los equipos #1 APS, #2 CMR y #4 GR. Se excluye al Equipo #3 porque corresponde al evaluador.

## Resultados sugeridos

| Equipo | Herramientas | Duración | Nota sugerida |
|---|---|---:|---:|
| #1 APS | Visual Paradigm y Figma Make | 27 min | 9,38/10 |
| #2 CMR | Claude y Taiga | 21 min | 9,38/10 |
| #4 GR | ReqView y Gemini | 37 min | 9,00/10 |

Las evaluaciones reconocen el dominio del tema, la explicación de conceptos, las demostraciones y las respuestas a preguntas. Los tiempos se conservan como datos objetivos frente a los 30 minutos asignados. Las notas son sugeridas; la calificación definitiva corresponde al docente.

## Rúbrica y cálculo

Cada informe incluye identificación, los seis indicadores D1–D6 con nivel y evidencia concreta, nota calculada y retroalimentación con un punto fuerte y un aspecto a mejorar. Se aplican los pesos oficiales: D1 10, D2 20, D3 15, D4 20, D5 25 y D6 10.

`N = (10D1 + 20D2 + 15D3 + 20D4 + 25D5 + 10D6) / 40`

## Compilación

El archivo `main.tex` genera el PDF consolidado, con un informe por página. En Overleaf utilizar pdfLaTeX. Los archivos de `informes/` son fuentes individuales y compilables.

```bash
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

`referencias.bib` se conserva como archivo bibliográfico del proyecto. No se inventan referencias no citadas directamente en los informes.

## Evidencias

La carpeta `evidencias/` contiene los tres registros TXT redactados a partir de los apuntes del evaluador. No se incorporan grabaciones de audio o video, de acuerdo con la guía.

La carpeta `informe/` queda creada para el material complementario que se decida guardar posteriormente; `.gitkeep` permite conservarla en Git.
