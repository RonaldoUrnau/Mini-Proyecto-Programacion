from gestor import GestorEnvios


def menu():
    gestor = GestorEnvios()

    while True:

        print("Sistema de gestion de envios")
        print("1. Registrar nuevo envío")
        print("2. Buscar por ticket")
        print("3. Listar por fecha")
        print("4. Buscar por rango")
        print("5. Salir")


        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            _pedir_datos_envio(gestor)
        elif opcion == "2":
            _buscar_ticket(gestor)
        elif opcion == "3":
            _listar_por_fecha(gestor)
        elif opcion == "4":
            _listar_por_rango(gestor)
        elif opcion == "5":
            print("Saliendo del sistema")
            break
        else:
            print("opción invalida. Ingrese un número del 1 al 5")


def _pedir_datos_envio(gestor):
    print("\n REGISTRAR NUEVO ENVÍO")
    print("Tipos disponibles:")
    print("  1. normal")
    print("  2. Express")
    print("  3. Fragil")

    tipo = input("Seleccione tipo de envio (1/2/3) ").strip()
    if tipo not in ("1", "2", "3"):
        print("tipo invalido")
        return

    remitente = input("Remitente: ").strip()
    destinatario = input("Destinatario: ").strip()

    try:
        peso = float(input("Peso (kg): "))
        distancia = float(input("Distancia (km): "))
    except ValueError:
        print("error: peso y distancia deben ser valores numericos")
        return

    cargo_adicional = 0
    if tipo == "3":
        try:
            cargo_adicional = float(input("cargo adicional por fragilidad ($): "))
        except ValueError:
            print("error: el cargo adicional debe ser un valor numerico")
            return

    gestor.registrar_envio(tipo, remitente, destinatario, peso, distancia, cargo_adicional)


def _buscar_ticket(gestor):
    print("\n BUSCAR POR NUMERO DE TICKET")
    numero = input("Ingrese el numero de ticket: ").strip()
    registro = gestor.buscar_por_ticket(numero)
    if registro:
        print("RESULTADO DE BUSQUEDA")
        for campo, valor in registro.items():
            print(f"  {campo.capitalize():<12}: {valor}")
    else:
        print("no se encontro ningún envío con ese ticket")


def _listar_por_fecha(gestor):
    print("\nLISTAR ENVÍOS POR FECHA")
    fecha = input("Ingrese la fecha (AAAA-MM-DD): ").strip()
    try:
        resultados = gestor.listar_por_fecha(fecha)
    except ValueError:
        print("Formato de fecha invalido Use AAAA-MM-DD.")
        return

    if resultados:
        print(f"\nEnvíos registrados el {fecha}:")
        for r in resultados:
            print(f"  Ticket: {r['ticket']} | Tipo: {r['tipo']} | "
                  f"{r['remitente']} -> {r['destinatario']} | ${r['costo']}")
        print(f"Total: {len(resultados)} envios")
    else:
        print(f"No se encontraron envíos para la fecha {fecha}")


def _listar_por_rango(gestor):
    print("\n BUSCAR POR RANGO DE FECHAS ")
    fecha_inicio = input("Fecha inicial (AAAA-MM-DD): ").strip()
    fecha_fin = input("Fecha final   (AAAA-MM-DD): ").strip()
    try:
        resultados = gestor.buscar_por_rango(fecha_inicio, fecha_fin)
    except ValueError:
        print("Formato de fecha inválido use AAAA-MM-DD.")
        return

    if resultados:
        print(f"\nEnvíos entre {fecha_inicio} y {fecha_fin}:")
        for r in resultados:
            print(f"  Ticket: {r['ticket']} | Tipo: {r['tipo']} | "
                  f"{r['remitente']} -> {r['destinatario']} | ${r['costo']}")
        print(f"Total: {len(resultados)} envio")
    else:
        print("No se encontraron envíos en ese rango")

if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print("\nsitema cerrado")
