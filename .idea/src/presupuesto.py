def pedir_lista():
    lista = []
    while True:
        nombre = input("Regalo (ENTER para terminar): ").strip()
        if nombre == "":
            break
        precio = float(input("Precio: "))
        cantidad = int(input("Cantidad: "))
        lista.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})
    return lista


def calcular_total(lista):
    return sum(item["precio"] * item["cantidad"] for item in lista)


def main():
    print("Introduce tu lista de regalos 🎄")
    lista = pedir_lista()

    total = calcular_total(lista)
    print(f"Total de la compra: {total}€")

    presupuesto = float(input("Tu presupuesto máximo: "))

    if total < presupuesto:
        print(f"Te sobra dinero 👍 Te sobran {presupuesto - total}€")
    elif total > presupuesto:
        print(f"Te falta dinero ❌ Te faltan {total - presupuesto}€")
    else:
        print("Has clavado el presupuesto 🎯")


if __name__ == "__main__":
    main()
