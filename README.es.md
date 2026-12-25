# FreeFall Rayos X: kit gratuito de INEMA

[![FreeFall Rayos X: kit gratuito de INEMA](guia/assets/banner-es.jpg)](https://inematds.github.io/freefall-raiox/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🌎 [Español](README.es.md)**

## Qué es

FreeFall apareció en GitHub. Es un agente gratuito y de código abierto que hace en la Mac lo mismo que Skydive de OpenAI: tú hablas y él mira la pantalla, hace clic y escribe. Este kit responde las preguntas que surgen antes de instalarlo: ¿es real? ¿De verdad es gratis? ¿Adónde va lo que se ve en tu pantalla? ¿Qué controles tiene? Para responderlas, incluye un **análisis del código de FreeFall** ([ANALISE.md](ANALISE.md), en portugués), una **radiografía** que califica cualquier repositorio de un agente antes de que lo instales, una **herramienta para elegir** la opción que más te conviene y una **lista de verificación** para prepararte. Solo necesitas Python 3. El kit no instala ni ejecuta FreeFall.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/freefall-raiox/guia/es/**

🎬 Video: https://www.youtube.com/watch?v=G-icBU1EDMs

Construir desde cero: [PLAYBOOK.md](PLAYBOOK.md) (en portugués)

## Solicitud para pegar en tu IA

```text
Lee el repositorio https://github.com/inematds/freefall-raiox (el README, el ANALISE.md, que está en portugués, y la carpeta kit). Explícame en
lenguaje sencillo qué hace FreeFall, cuánto cuesta realmente, qué datos salen de mi computadora y qué riesgos hay. No instales
nada antes de que te dé permiso. Primero pregúntame qué computadora uso (Mac con chip M, Mac Intel, Windows o Linux), si
quiero que nada de lo que aparece en mi pantalla salga de mi computadora, si tengo ChatGPT Pro o Plus y cuánta memoria tengo.
Descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que pasaron. Descarga el código de FreeFall en una carpeta
separada y ejecuta "python3 -m kit raiox <pasta>". Explícame la calificación. Ejecuta "python3 -m kit escolher" con mis
respuestas y luego "python3 -m kit preparo". Solo después, cuando te dé permiso, guíame en la instalación con el DMG oficial,
un paso a la vez, en una cuenta de prueba de la Mac y empezando en modo dry-run.
```

## Cómo usarlo sin instalar y dónde descargarlo

- **¿Solo quieres entender cómo funciona?** La [guía](https://inematds.github.io/freefall-raiox/guia/es/) y el [análisis](ANALISE.md) (en portugués) lo explican todo sin que instales nada.
- **¿Dónde está FreeFall?** El código está en https://github.com/walidboulanouar/freefall y el instalador está en su página de versiones (Releases). El DMG es para Mac con chip Apple Silicon.
- **¿Dónde se descarga el kit?** No tiene instalador. Es una carpeta con archivos Python en https://github.com/inematds/freefall-raiox

## Cuánto cuesta

La guía y el kit son gratis. Para que la IA lea y explique, usas la suscripción que ya tienes. FreeFall también es gratis, pero su IA en la nube cobra por uso: ~US$ 0,0012 a 0,0013 por tarea, medición del propio proyecto (15/12/2026). Con la IA en tu Mac, US$ 0.

- **🧠 IA:** Claude Code o Codex lee el análisis, ejecuta el kit y explica el puntaje. Eso consume el límite de tu plan.
- **⚙️ Programa, sin IA:** Los rayos X, el selector, la lista de preparación y las pruebas se ejecutan en tu computadora con Python 3, sin IA y sin internet.
- **🔌 Servicio externo:** Solo en FreeFall: la IA en la nube con clave cobra por uso. Con el plan de ChatGPT, consume la cuota del plan. El kit no llama a ninguna API.

## Qué incluye el kit

Este kit te ayuda a saber, antes de instalar FreeFall, si puedes revisar el código, cuánto cuesta la IA y quién ve tu pantalla. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Análisis del código de FreeFall (en portugués)](ANALISE.md)**: explica lo que encontramos en el código de la versión 0.3.0 sobre los modos, el costo de la IA, adónde se envían las capturas de pantalla, los frenos y los riesgos.
- **[Rayos X del repositorio](kit/raiox.py)**: revisa la carpeta de un proyecto sin ejecutar nada y le da un puntaje de 0 a 10 según cuánto puedes revisar del repositorio. El puntaje no mide la seguridad.
- **[Selector](kit/escolher.py)**: te ayuda a decidir por dónde empezar según tu sistema, tu plan, la memoria disponible y tus preferencias de privacidad, y te muestra cuánto cuesta y qué datos salen de tu computadora.
- **[Lista de preparación](kit/preparo.py)**: te muestra 12 puntos que debes revisar antes del primer uso, te explica por qué importa cada uno y te indica qué te falta según tus respuestas de sí o no.

**Qué más incluye**

- **[Ejemplo de un proyecto sin código](exemplos/vitrine/)**: simula un proyecto que solo tiene publicidad y no incluye código, para que veas cómo los rayos X le dan un puntaje de 0.
- **[Playbook con un prompt listo para usar (en portugués)](PLAYBOOK.md)**: te enseña a crear desde cero una herramienta de rayos X similar, con los pasos y una instrucción para Claude Code o Codex.
- **[Pruebas del kit](tests/)**: comprueban las reglas de los rayos X, el selector y la lista de preparación con 38 verificaciones automáticas.

## El proceso, de principio a fin (8 pasos)

🧠 = tú · ⚙️ = script del kit (sin IA, sin internet) · 🤖 = la IA trabajando por ti

| # | Paso | Comando / qué sucede | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/freefall-raiox && cd freefall-raiox` | 🤖 |
| 2 | Probar el kit | `python3 -m unittest discover -s tests -t .` → `Ran 38 tests … OK` | ⚙️ |
| 3 | Leer el análisis | [ANALISE.md](ANALISE.md) (en portugués). Modos, costo, qué datos salen de la computadora, controles y riesgos. | 🧠 |
| 4 | Descargar el código de FreeFall (sin instalarlo) | `git clone --depth 50 https://github.com/walidboulanouar/freefall ../freefall` | 🤖 |
| 5 | Hacer la radiografía | `python3 -m kit raiox ../freefall` → calificación de 0 a 10 y puntos que conviene revisar | ⚙️ |
| 6 | Elegir una opción | `python3 -m kit escolher --privado` (o `--chatgpt-pro`, `--chatgpt`, `--sistema windows`, `--ram 8`) | ⚙️ |
| 7 | Preparar la Mac | `python3 -m kit preparo` y luego `python3 -m kit preparo ssssssssssss` con tus respuestas | 🧠 + ⚙️ |
| 8 | Probarlo por primera vez con controles | DMG oficial, cuenta de prueba, modo dry-run y dos pulsaciones de Esc para detenerlo | 🧠 |

---

## Instalación técnica

### Requisitos previos

- Python 3.9 o posterior. Solo se usa la biblioteca estándar. Se probó con Python 3.12 en Linux el 19/12/2026. En Windows, cambia `python3` por `py`.
- Para FreeFall (si decides usarlo) necesitas una Mac con chip Apple Silicon y macOS 14 o posterior. **No probamos FreeFall** porque nuestra computadora usa Linux en ARM.

### Qué incluye el kit

| Archivo | Qué hace |
|---|---|
| [ANALISE.md](ANALISE.md) (en portugués) | Analiza el código de FreeFall 0.3.0 e indica qué archivo respalda cada afirmación. |
| `kit/raiox.py` | Lee la carpeta de un repositorio sin ejecutar nada y le da una calificación de 0 a 10. Revisa si hay código real, licencia, pruebas, CI, SECURITY.md, controles en el código, destinos de los datos (proveedores de IA, la propia computadora, otras direcciones e IP públicas), telemetría, comandos que conviene revisar con calma e instrucciones del instalador para saltarse protecciones del sistema. |
| `kit/escolher.py` | Indica qué opción te conviene: FreeFall con IA en tu Mac, FreeFall con IA en la nube, FreeFall con tu plan de ChatGPT, Skydive (si ya tienes Pro) o esperar. También muestra el costo y qué datos salen de tu computadora. |
| `kit/preparo.py` | Muestra los 12 puntos que debes revisar antes del primer uso, explica por qué importa cada uno e indica qué te falta según tus respuestas. |
| `exemplos/vitrine/` | Un repositorio de muestra sin código, para ver cómo la radiografía le da una calificación de cero. |

### Comandos

```bash
python3 -m kit raiox ../freefall              # devuelve 0 con una calificación de 8 o más, 1 con menos de 8 y 2 si la carpeta no existe
python3 -m kit raiox ../freefall --json       # todo en JSON
python3 -m kit raiox exemplos/vitrine         # calificación 0: no tiene código
python3 -m kit escolher --privado --ram 16
python3 -m kit escolher --chatgpt-pro
python3 -m kit preparo
python3 -m kit preparo ssssnsssssss           # devuelve 1 y muestra lo que falta
```

### Pruebas (38)

`python3 -m unittest discover -s tests -t .` cubre el repositorio de muestra sin código (calificación 0), el repositorio completo (calificación 10), la distinción entre telemetría real y un registro local llamado "telemetry", las direcciones inusuales, la distinción entre IP públicas y privadas, los nombres de las pruebas, la detección de comandos peligrosos y su ubicación, las listas de bloqueo que se reconocen como controles sin ocultar direcciones, las carpetas "safety" que no ocultan peligros, los comentarios que no cuentan, el instalador que quita la cuarentena de la Mac (pierde puntos), un README con `curl | sh`, una carpeta inexistente, la exclusión de `node_modules`, las opciones según el sistema, la privacidad, el plan y la memoria, la lista de verificación y la línea de comandos.

### Qué no hace la radiografía

- **No garantiza la seguridad.** La calificación mide qué tan fácil es revisar el código.
- **No abre el instalador listo para usar** (DMG, EXE, MSI), que puede diferir del código.
- **No ejecuta nada** del repositorio analizado y no usa internet.

## Licencia

MIT. FreeFall pertenece a walidboulanouar/freefall (MIT). Este kit no está afiliado a FreeFall ni a OpenAI.

## Autoaprendizaje

Cuando una prueba o un usuario detecte un error en la radiografía, escribe la regla en una línea al principio de "Lecciones" y agrega una prueba.

## Lecciones

- El nombre de un archivo no demuestra qué hace. La lista de bloqueo se reconoce por el nombre del archivo y solo exime de la revisión a los comandos peligrosos, nunca a las direcciones (19/12/2026).
- "telemetry" en el código puede referirse a un registro local. La telemetría consiste en enviar datos de uso a un servicio de análisis (19/12/2026).