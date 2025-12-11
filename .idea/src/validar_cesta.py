import json
from pathlib import Path

ruta = Path(__file__).resolve().parent.parent / "data" / "stock.json"

if ruta.exists():
    stock = json.loads(ruta.read_text(encoding="utf-8"))
else:
    stock = {}

print("\n📦 STOCK INICIAL")
for producto, datos in stock.items():
    print(f"- {producto}: {datos['precio']}€   |   Stock: {datos['stock']}")

total = 0
cesta = {}

while True:
    p = input("\nProducto (ENTER para terminar): ").strip()

    if p == "":
        break

    c = int(input("Cantidad: "))

    if p not in stock:
        print("❌ Ese producto no existe")
        continue

    if c > stock[p]["stock"]:
        print("❌ No hay suficiente stock")
        continue

    total += stock[p]["precio"] * c
    stock[p]["stock"] -= c
    cesta[p] = cesta.get(p, 0) + c

print("\n🛒 CESTA FINAL")
for prod, cant in cesta.items():
    print(f"- {prod}: {cant} uds")

print(f"\n💰 TOTAL: {total}€")

print("\n📦 STOCK ACTUALIZADO")
for producto, datos in stock.items():
    print(f"- {producto}: {datos['precio']}€   |   Stock restante: {datos['stock']}")

ruta.write_text(json.dumps(stock, indent=2, ensure_ascii=False))
