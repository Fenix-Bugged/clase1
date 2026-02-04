edad= int(input("Ingrese su edad: "))
nacionalidad = input("Ingrese su nacionalidad: ")

if edad >18 and nacionalidad =="Colombiano":
    print("Eres mayor de edad y puedes votar")
elif edad >18 and nacionalidad =="Peruano":
    print("Eres mayor de edad pero no puedes votar")
elif edad <18 and nacionalidad =="Colombiano":
    print("Eres menor de edad, no puedes votar")