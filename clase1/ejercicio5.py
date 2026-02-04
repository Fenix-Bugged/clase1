#datos de usuario
nombre= "Oscar"
contraseña = 1234

#el proceso de autenticacion
nombre = input("Ingrese su nombre: ")
contraseña = int(input("Ingrese su contraseña: "))

if nombre == "Oscar" and contraseña == 1234:
    print("Bienvenido Oscar")
else:
    print("El usuario o contraseña no son correctos")