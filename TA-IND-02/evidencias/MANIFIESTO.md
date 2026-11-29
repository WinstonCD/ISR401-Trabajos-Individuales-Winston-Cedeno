# Manifiesto de participantes (sin datos personales)

Los consentimientos y demás evidencias originales se guardan en una carpeta institucional privada (@uteq.edu.ec) compartida con el docente. Aquí solo se registra nombre de archivo, fecha, duración y huella SHA-256.

Las respuestas se recogieron con dos formularios de Google (sin nombre ni correo) y se exportaron sin modificar. En Kano, cada participante corresponde a una fila del CSV, en el orden de la marca de tiempo. En la votación el formulario es anónimo y no registró el perfil, por lo que V1 a V3 identifican a los tres votantes pero no a una fila concreta. Zona horaria de las marcas: GMT-5.

Huellas SHA-256 de las exportaciones (se calculan con `Get-FileHash <archivo> -Algorithm SHA256`):

| Archivo | SHA-256 |
|---|---|
| `datos/kano.csv` | `f30abe29ba2774d1e08b69941621705e26a3e4c552e0d512c2ac3abe615d54be` |
| `datos/votacion.csv` | `d23ea78beabda291d8ae0d99a0801197c31a3a2794bbd3387ef3b5b3b1710df8` |

## Respaldo de las respuestas en Google Forms

Impresiones a PDF de la vista de respuestas individuales de cada formulario, generadas con Google Chrome el 2026-11-28 a las 19:26 y 19:27 (GMT-5). Se comprobó que su contenido coincide con `datos/kano.csv` (5 respuestas, 80 de 80 respuestas Kano y los 5 perfiles) y con `datos/votacion.csv` (3 votaciones, 60 de 60 valores).

| Archivo (carpeta privada) | Contenido | SHA-256 |
|---|---|---|
| `Kano_respuestas.pdf` | 5 respuestas, 9 páginas cada una | `50f2ab1ef0a5342aa32dcbce18c4e04d2187d8118a658a361014d69aecad7ac1` |
| `Votacion_respuestas.pdf` | 3 respuestas, 4 páginas cada una | `fea128eb2f938691c0f49296165dd55436000307d88b983ef8e478ebce8168fa` |

## Cuestionario Kano (5 participantes)

| Código | Perfil | Registro | Fecha y hora | Duración (min) | Evidencia en carpeta privada |
|---|---|---|---|---|---|
| K1 | Propietario o administrador | `datos/kano.csv`, fila 1 | 2026-11-27 09:29:52 | 2 a 3 (declarada por el participante) | `Kano_respuestas.pdf`, págs. 1-9; sin captura del chat de contacto |
| K2 | Cliente | `datos/kano.csv`, fila 2 | 2026-11-27 09:30:59 | 2 a 3 (declarada por el participante) | `Kano_respuestas.pdf`, págs. 10-18; sin captura del chat de contacto |
| K3 | Mecánico o empleado | `datos/kano.csv`, fila 3 | 2026-11-27 09:31:35 | 2 a 3 (declarada por el participante) | `Kano_respuestas.pdf`, págs. 19-27; sin captura del chat de contacto |
| K4 | Cliente | `datos/kano.csv`, fila 4 | 2026-11-27 09:32:09 | 2 a 3 (declarada por el participante) | `Kano_respuestas.pdf`, págs. 28-36; sin captura del chat de contacto |
| K5 | Mecánico o empleado | `datos/kano.csv`, fila 5 | 2026-11-27 09:32:54 | 2 a 3 (declarada por el participante) | `Kano_respuestas.pdf`, págs. 37-45; sin captura del chat de contacto |

## Votación ponderada (3 participantes)

| Código | Perfil | Registro | Fecha y hora | Duración (min) | Evidencia en carpeta privada |
|---|---|---|---|---|---|
| V1 | Propietario o administrador | `datos/votacion.csv` (formulario anónimo: no se identifica la fila) | 2026-11-27, entre 09:36 y 09:40 | 2 a 3 (declarada por el participante) | `Votacion_respuestas.pdf` (3 respuestas); sin captura del chat de contacto |
| V2 | Mecánico o empleado | `datos/votacion.csv` (formulario anónimo: no se identifica la fila) | 2026-11-27, entre 09:36 y 09:40 | 2 a 3 (declarada por el participante) | `Votacion_respuestas.pdf` (3 respuestas); sin captura del chat de contacto |
| V3 | Cliente | `datos/votacion.csv` (formulario anónimo: no se identifica la fila) | 2026-11-27, entre 09:36 y 09:40 | 2 a 3 (declarada por el participante) | `Votacion_respuestas.pdf` (3 respuestas); sin captura del chat de contacto |

## Nota sobre el respaldo

No se conservan capturas de las conversaciones de contacto con los participantes. El respaldo disponible son las exportaciones originales de Google Forms (CSV y PDF) con sus huellas SHA-256. Los participantes pueden ser contactados por el autor si el docente lo solicita.

## Observaciones

- El consentimiento de cada participante consta en el campo obligatorio «Acepto participar» de ambos formularios, que figura en las exportaciones.
- No se conservaron capturas ni constancias del contacto con los participantes. El respaldo disponible son las exportaciones de Google Forms (`datos/*.csv` y los dos PDF descritos arriba).
- Los formularios no recogen nombre, correo ni teléfono.
