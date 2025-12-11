import json
from pathlib import Path

# Ruta correcta → sube un nivel y entra a data/
CATALOGO_FILE = Path(__file__).resolve().parent.parent / "data" / "catalogo.json"


def cargar_catalogo():
    # Si no existe → lo creamos vacío
    if not CATALOGO_FILE.exists():
        CATALOGO_FILE.write_text("{}", encoding="utf-8")
        return {}

    # Si existe pero está vacío → devolvemos {}
    contenido = CATALOGO_FILE.read_text(encoding="utf-8").strip()
    if contenido == "":
        return {}

    # Intentar cargar el JSON
    try:
        return json.loads(contenido)
    except json.JSONDecodeError:
        print("⚠️ El archivo catalogo.json estaba corrupto, lo reinicio.")
        return {}


def guardar_catalogo(cat):
    CATALOGO_FILE.parent.mkdir(parents=True, exist_ok=True)
    CATALOGO_FILE.write_text(
        json.dumps(cat, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )


def pedir_regalo():
    nombre = input("Nombre del regalo: ")
    precio = float(input("Precio: "))
    return nombre, precio


def main():
    cat = cargar_catalogo()

    print("Introduce al menos 6 regalos 🎁")
    while len(cat) < 6:
        nombre, precio = pedir_regalo()
        cat[nombre] = precio

    guardar_catalogo(cat)

    print("Catálogo actual:")
    for n, p in cat.items():
        print(f"- {n}: {p}€")

    if input("¿Añadir otro regalo? (s/n): ").lower() == "s":
        nombre, precio = pedir_regalo()
        cat[nombre] = precio

    if input("¿Rectificar precio de un regalo? (s/n): ").lower() == "s":
        nombre = input("Nombre del regalo: ")
        if nombre in cat:
            cat[nombre] = float(input("Nuevo precio: "))
        else:
            print("Ese regalo no existe.")

    guardar_catalogo(cat)
    print("Guardado correctamente 🎄✨")


if __name__ == "__main__":
    main()
