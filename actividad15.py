opcion=0
lista=[]
while opcion!=5:
    try:
        print("\n[1] Ingresar usuario")
        print("[2] Mostrar usuarios registrados")
        print("[3] Iniciar sesion")
        print("[4] Eliminar usuario")
        print("[5] Salir del menú")
        opcion=int(input("Elija una opcion (unicamente números enteros): "))
        if opcion in [1,2,3,4,5]:
            match opcion:
                case 1:
                    print("\nINGRESAR USUARIO")
                    volver=input("\nsi desea volver al menú presione 'x', de lo contrario presione otra letra: ")
                    if volver == "x" or volver == "X":
                        print("\nVolviendo al menú...")
                    else:
                        usuario = input("\nIngrese un nombre de usuario: ")
                        contrasena=int(input("Ingrese una contraseña(unicamente números): "))
                        lista.append((usuario,contrasena))
                        print("Usuario registrado exitosamente")
                case 2:
                    print("\nMOSTRAR USUARIOS REGISTRADOS")
                    volver=input("\nsi desea volver al menú presione 'x', de lo contrario presione otra letra: ")
                    if volver == "x" or volver == "X":
                        print("\nVolviendo al menú...")

        else:
            print("El número ingresado no esta entre las opciones del menú")
    except ValueError:
        print ("Ingreso un dato incorrecto, vuelvalo a repetir")
