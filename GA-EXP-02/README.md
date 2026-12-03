# GA-EXP-02 · Informe de coevaluación de exposiciones

**Asignatura:** Ingeniería de Requisitos (ISR-401)  
**Actividad:** GA-EXP-02 – Informe de la coevaluación de la exposición de sus compañeros  
**Exposición observada:** GA-SUM-02 (EXP-1)  
**Evaluador:** Cedeño Avila Winston Damian  
**Equipo evaluador:** Equipo #3 Jira y ChatGPT, CNVR  
**Fecha:** 2 de diciembre de 2026

## Estructura
```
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
└── informes/
    ├── grupo-01-APS.tex
    ├── grupo-02-CMR.tex
    └── grupo-04-GR.tex
```

Se evalúan los equipos #1 APS, #2 CMR y #4 GR. Se excluye al Equipo #3 porque es el equipo del evaluador.

## Evidencias
La carpeta `evidencias/` contiene tres registros TXT, uno por cada equipo observado. Cada archivo organiza las notas tomadas durante la exposición: técnicas explicadas, herramientas, demostraciones, incidencias y duración. Son apuntes del evaluador, no transcripciones literales ni grabaciones.

## Compilación
En Overleaf seleccionar **pdfLaTeX**. Localmente:
```bash
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```
El archivo `referencias.bib` se conserva como archivo bibliográfico del proyecto. Añadir únicamente fuentes que hayan sido efectivamente consultadas y que aparezcan en las diapositivas o informes.

## Correspondencia con la guía-rúbrica
- Un informe por cada equipo observado, sin evaluar al propio.
- Identificación del evaluador, equipo evaluador, equipo evaluado, tema, actividad y fecha.
- Seis dimensiones D1–D6, con nivel y evidencia concreta.
- Nota sugerida con los pesos oficiales: D1 10 %, D2 20 %, D3 15 %, D4 20 %, D5 25 % y D6 10 %.
- Retroalimentación con un punto fuerte y un aspecto de mejora específico.
- Extensión prevista: una a dos páginas por equipo.

## Observaciones sobre las exposiciones
Los registros reflejan que los equipos explicaron sus técnicas y herramientas y realizaron demostraciones. En particular, el equipo #4 trabajó con ReqView y Gemini; Gilces realizó la demostración práctica, mientras Rivera participó en la exposición sin realizar una demostración individual. Esto no significa que Rivera no haya expuesto.

Las duraciones observadas fueron: APS 27 minutos, CMR 21 minutos y GR 37 minutos; el tiempo asignado era de 30 minutos. Se consignan como datos de observación, no como juicios sobre el dominio del tema.

## Notas sugeridas
Las notas sugeridas deben coincidir con los niveles D1–D6 que aparecen en cada informe y con la fórmula oficial. La calificación definitiva corresponde al docente. Revisar el PDF compilado después de cualquier modificación de los archivos fuente.

## Integridad académica
Los TXT documentan las notas del evaluador. No se inventan preguntas, respuestas, números de diapositivas, fuentes ni capturas que no consten en los apuntes. No se incluyen grabaciones de audio o video.
