
import json
from pathlib import Path
from datetime import datetime

PROJECT = {
    "title": "El Lápiz de Cal",
    "genre": "Drama Biográfico / Inspiracional",
    "resolution": "5120x2880",
    "country": "República Dominicana",
    "location": "Pimentel, provincia Duarte",
    "characters": [
        "Pedro",
        "Mayor",
        "Masú",
        "Juan (el Mudo)",
        "Antonio"
    ],
    "soundtrack": (
        "Orquesta cinematográfica dominicana, "
        "percusión orgánica, cuerdas y piano épico."
    ),
    "scenes": [
        {
            "number": 1,
            "setting": "Cementerio de Matuán - Día",
            "description": (
                "Pedro, de 12 años, carga ladrillos "
                "bajo el intenso sol dominicano. "
                "El cemento, el sudor y el silencio "
                "representan el peso de su destino."
            )
        },
        {
            "number": 2,
            "setting": "Cocina de Masú - Noche",
            "description": (
                "Masú aplica mentol en las manos "
                "lastimadas de Pedro. Una escena "
                "íntima de amor maternal."
            )
        },
        {
            "number": 3,
            "setting": "Cuarto de Pedro - Madrugada",
            "description": (
                "Pedro estudia con un lápiz bajo "
                "una luz tenue. Sus manos conservan "
                "las marcas del trabajo."
            )
        },
        {
            "number": 4,
            "setting": "Oficina de Auditoría - Presente",
            "description": (
                "Pedro adulto analiza estados "
                "financieros y dirige una conferencia."
            )
        },
        {
            "number": 5,
            "setting": "Fundación Hermandad Los Baldera",
            "description": (
                "Pedro comparte su experiencia "
                "con jóvenes y transmite un mensaje "
                "de educación y superación."
            )
        }
    ]
}


def generate_scene_prompt(scene):
    return f"""
PROYECTO: {PROJECT['title']}

ESCENA: {scene['number']}
LOCALIZACIÓN: {scene['setting']}

DESCRIPCIÓN:
{scene['description']}

DIRECCIÓN VISUAL:
- Cinematografía hiperrealista.
- Resolución objetivo 5K.
- Formato panorámico 16:9.
- Iluminación cinematográfica.
- Expresiones humanas naturales.
- Continuidad de vestuario y personajes.
- Ambientación auténtica dominicana.
- Composición profesional.
- Color grading cinematográfico.

SONIDO:
{PROJECT['soundtrack']}

IMPORTANTE:
Respetar la época, edad y apariencia
de los personajes en cada escena.
"""


def build_production():
    output = Path("produccion_lapiz_de_cal")
    output.mkdir(exist_ok=True)

    for scene in PROJECT["scenes"]:
        filename = output / f"escena_{scene['number']:02}.txt"

        filename.write_text(
            generate_scene_prompt(scene),
            encoding="utf-8"
        )

    project_file = output / "proyecto.json"

    project_file.write_text(
        json.dumps(PROJECT, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    report = {
        "project": PROJECT["title"],
        "scenes": len(PROJECT["scenes"]),
        "resolution": PROJECT["resolution"],
        "generated": datetime.now().isoformat(),
        "status": "Production package generated"
    }

    (output / "reporte.json").write_text(
        json.dumps(report, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print("PRODUCCIÓN GENERADA")
    print(f"Proyecto: {PROJECT['title']}")
    print(f"Escenas: {len(PROJECT['scenes'])}")
    print(f"Resolución objetivo: {PROJECT['resolution']}")
    print(f"Carpeta: {output.resolve()}")


if __name__ == "__main__":
    build_production()
