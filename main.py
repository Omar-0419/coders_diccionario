coders = {
    1: {
        "id": 1048229292,
        "nombre": "Jander",
        "apellido": "Arguello",
        "edad": 30,
        "nvlIngles": "-A0"
    },
    2: {
        "id": 1048229296,
        "nombre": "Luisa",
        "apellido": "De la Rosa",
        "edad": 19,
        "nvlIngles": "C30"
    },
    3: {
        "id": 1048229297,
        "nombre": "Maria",
        "apellido": "Sanchez",
        "edad": 19,
        "nvlIngles": "C1"
    }
}

def agregar_coder():
    try:
        id = int(input("ID: "))
        nombre = input("Nombre: ")
        apellido = input("Apellido: ")
        edad = int(input("Edad: "))
        nvl_ingles = input("Nivel de inglés: ")
        nuevo = len(coders) + 1

        # Nuevo coder
        coders[nuevo] = {"id": id,"nombre": nombre, "apellido": apellido,"edad": edad, "nvlIngles": nvl_ingles}
    
    except ValueError:
        print("Valor incorrecto, verifique que los datos ingresados vayan de acuerdo a lo solicitado")


def buscar_coder():
    try:

        busqueda_id = int(input("ID que desea buscar: "))
        coder_encontrado = None

        for llave, coder in coders.items():
            if coder["id"] == busqueda_id:
                coder_encontrado = coder

        print(coder_encontrado)

    except ValueError:
        print("Valor incorrecto, verifique que los datos ingresados vayan de acuerdo a lo solicitado")

def eliminar_coder():
    try:
        eliminar = int(input("ID que desea eliminar: "))

        for llave, coder in coders.items():
            if coder["id"] == eliminar:
                eliminar = llave
        
        coders.pop(eliminar)
    
    except ValueError:
        print("Valor incorrecto, verifique que los datos ingresados vayan de acuerdo a lo solicitado")

def actualizar_coder():
    busqueda_id = int(input("ID que desea buscar: "))
    coder_encontrado = None
    encontrar = False

    for llave, coder in coders.items():
        if coder["id"] == busqueda_id:
            coder_encontrado = coder
            print(coder_encontrado)
            dato = input(f"¿Qué dato desea actualizar del coder {coder_encontrado['nombre']}?: ").lower()
            encontrar = True

            if dato == "id":
                nuevo_dato = int(input("Ingrese ID a actualizar del coder: "))
                coder_encontrado["id"] = nuevo_dato
            
            elif dato == "nombre":
                nuevo_dato = input("Ingrese nombre a actualizar del coder: ")
                coder_encontrado["nombre"] = nuevo_dato
            
            elif dato == "apellido":
                nuevo_dato = input("Ingrese apellido a actualizar del coder: ")
                coder_encontrado["apellido"] = nuevo_dato
            
            elif dato == "edad":
                nuevo_dato = int(input("Ingrese edad a actualizar del coder: "))
                coder_encontrado["edad"] = nuevo_dato
            
            elif dato == "nvlingles":
                nuevo_dato = input("Ingrese nivel de inglés a actualizar del coder: ")
                coder_encontrado["nvlIngles"] = nuevo_dato

            else:
                print("Dato inexistente")
        
    if encontrar == False:
        print("El ID ingresado no se encuentra registrado.")

selec = ""

while selec != "salir" and selec != "6":

    print("1. Ver coders registrados\n2. Agregar coder\n3. Buscar coder\n4. Eliminar coder\n5. Actualizar datos del coder\n6. Salir")
    selec = input("Ingrese una opción: ").lower()

    if selec == "ver coders registrados" or selec == "1":
        print(coders)
    
    elif selec == "agregar coder" or selec == "2":
        agregar_coder()
    
    elif selec == "buscar coder" or selec == "3":
        buscar_coder()
    
    elif selec == "eliminar coder" or selec == "4":
        eliminar_coder()
    
    elif selec == "actualizar datos del coder" or selec == "5":
        actualizar_coder()
    
    elif selec == "salir" or selec == "6":
        print("Ha salido del programa")
    
    else:
        print("Opción no válida")