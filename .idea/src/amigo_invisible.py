import csv
import random
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
CSV_IN = DATA_DIR / "amigo_invisible.csv"
CSV_OUT = DATA_DIR / "parejas.csv"


def leer_participantes():
    with CSV_IN.open(encoding="utf-8") as f:
        reader = csv.reader(f)
        return [row[0] for row in reader if row]


def guardar_parejas(parejas):
    with CSV_OUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Regalador", "Regalado"])
        for a, b in parejas:
            writer.writerow([a, b])


def main():
    participantes = leer_participantes()

    random.shuffle(participantes)
    parejas = [(participantes[i], participantes[(i + 1) % len(participantes)])
               for i in range(len(participantes))]

    print("\n🎁 Parejas del amigo invisible 🎁")
    for a, b in parejas:
        print(f"{a} → {b}")

    guardar_parejas(parejas)
    print("\nParejas guardadas en parejas.csv 🎉")


if __name__ == "__main__":
    main()
