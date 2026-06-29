# gestor.py
contrasenas = {}

while True:
    print("\n1. Guardar 2. Ver 3. Salir")
    op = input("Elige: ")
    
    if op == "1":
        app = input("App: ")
        clave = input("Contraseña: ")
        contrasenas[app] = clave
        print("Guardado!")
    elif op == "2":
        app = input("App a buscar: ")
        print(contrasenas.get(app, "No existe"))
    else:
        break
    