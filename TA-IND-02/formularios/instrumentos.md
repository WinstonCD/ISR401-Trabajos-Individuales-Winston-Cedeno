# Instrumentos aplicados

Los dos formularios se crearon con `scripts/crear_formularios.gs` (Google Apps Script).

- **Kano**: consentimiento, relación con los talleres (propietario, mecánico o cliente) y, para cada una de las 8 características (C1 a C8), una pregunta funcional (C#-F) y una disfuncional (C#-D) con cinco opciones: Me gusta, Es básico / lo espero, Me da igual, Lo tolero, No me gusta.
- **Votación ponderada**: consentimiento y 20 campos numéricos (0 a 100), uno por requisito, que deben sumar exactamente 100.

Los formularios no solicitan nombre ni correo. Las exportaciones CSV se guardan como `datos/kano.csv` y `datos/votacion.csv`.
