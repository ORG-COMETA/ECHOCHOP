# Scripts de GitHub

Crean las etiquetas, los hitos y los issues del backlog inicial a partir de [`backlog.csv`](backlog.csv).

## Requisitos

- Python 3.
- [GitHub CLI](https://cli.github.com/) (`gh`) instalada y con sesión iniciada (`gh auth login`).
- Permiso para crear issues, etiquetas e hitos en el repositorio.

## Uso

```bash
# 1. Simulación: muestra qué crearía, sin tocar GitHub
python scripts/github/create_issues.py

# 2. Crear de verdad
python scripts/github/create_issues.py --apply --repo OWNER/REPO

# Solo algunas áreas (por ejemplo, la configuración del repositorio y las decisiones)
python scripts/github/create_issues.py --apply --repo OWNER/REPO --only repo,arquitectura
```

## Cómo funciona

- Crea 16 etiquetas base más una `area:` por cada área, y los 5 hitos con su fecha. Si ya existen, las actualiza o las omite.
- Crea los issues **en orden de dependencias** y escribe en cada cuerpo los números reales de los issues de los que depende.
- Omite los issues cuyo título ya existe, así que se puede volver a ejecutar sin duplicar.
- Cada issue lleva sus etiquetas de tipo, squad, prioridad y área, su hito, sus criterios de aceptación y la Definition of Ready.

## Después de crearlos

1. Agregarlos al tablero de GitHub Projects.
2. Asignar responsables.
3. Mover a **Ready** los de la semana 1 que cumplan la Definition of Ready.

## Límites

- El script **no asigna personas** ni agrega los issues al tablero.
- Solo se probó en modo de simulación; la primera ejecución real conviene hacerla con `--only repo` en un repositorio de prueba.
- Para cambiar un issue creado, se edita en GitHub: el script no actualiza issues existentes.
