opcion=0
lista=[]
while opcion!=5:
    try:
        print("[1] Ingresar usuario")
        print("[2] Mostrar usuarios registrados")
        print("[3] Iniciar sesion")
        print("[4] Eliminar usuario")
        print("[5] Salir del menú")
        opcion=int(input("Elija una opcion (unicamente números enteros): "))
        if opcion in [1,2,3,4,5]:
            match opcion:
                case 1:
                    print("Ingresar usuario")
                    usuario=input("Ingrese nombre de usuario: ")
        else:
            print("El número ingresado no esta entre las opciones del menú")
    except ValueError:
        print ("Ingreso un dato incorrecto, vuelvalo a repetir")
