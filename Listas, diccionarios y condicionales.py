personas = ["Ana", "Luis", "Carlos", "María", "Pedro"]

edades = {
    "Ana": 30,
    "Luis": 25,
    "Carlos": 28,
    "María": 22,
    "Pedro": 35
}

nombre = input("Ingresa un nombre: ")

if nombre in personas:
    print(nombre + " tiene " + str(edades[nombre]) + " años.")
else:
    print("La persona no fue encontrada.")
  
