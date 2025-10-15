# Solucion del taller punto 1
a = [7, 3, 9, 5, 9]
print(a[0])  
print(a[3]) 
print(a[len(a) - 1]) 

# se usa a[-1], para asignar el ultimo elemento de la regla

# # solucion del taller punto 2
notas = [12, 8, 15, 19, 10, 14]

contador = 0

for nota in notas:
    if nota >= 14:
        contador += 1

print("notas ≥ 14:", contador)

# solucion del taller parte 3

edades = [0, 0, 0, 0, 0]

valores = [21, 18, 30, 25, 19]
for i in range(5):
    edades[i] = valores[i]
for i in range(5):
    print(f"{i} -> {edades[i]}")

# solucion taller parte 4

nombres = ['Ana', 'Luis', 'Mar', 'Sofi']
print("Lista:", nombres)
for i in range(len(nombres)):
    if nombres[i] == 'Mar':
        nombres[i] = 'María'
        print("Nombre actualizado:", nombres[i])
print("Lista completa:", nombres)

# solucion taller parte 5

arr = [10, 20, 30, 40, None]
print("Estado inicial:", arr)
for i in range(len(arr) - 1, 2, -1):  
    arr[i] = arr[i - 1]             
    print(f"Después de mover arr[{i - 1}] a arr[{i}]:", arr)
arr[2] = 25
print("Después de insertar 25 en arr[2]:", arr)

# solucion taller parte 6

arr = [4, 6, 8, 10, 12]
print("Lista:", arr)
for i in range(2, len(arr) - 1):
    arr[i] = arr[i + 1]
    print(f"Despues arr[{i + 1}] a arr[{i}]:", arr)
arr[-1] = None
print("Despues de poner None:", arr)

# solucion parte 7

datos = [7, 2, 9, 4, 2]
buscado = 2
encontrado = False
for i in range(len(datos)):
    if datos[i] == buscado:
        print("Encontrado en indicee:", i)
        encontrado = True
        break
if not encontrado:
    print("No encontrado")

# solucion parte 8

a = [5, 1, 4, 2]
n = len(a)

print("Lista:", a)
for pasada in range(n - 1):
    intercambiado = False
    for i in range(n - 1 - pasada):
        if a[i] > a[i + 1]:
            a[i], a[i + 1] = a[i + 1], a[i]
            intercambiado = True
    print(f"Despues pasada {pasada + 1}:", a)
    if not intercambiado:
        break
print("Arreglo final:", a)

# solucion del taller punto 10

a = [9, 7, 8, 3]
print("inicial, a")

for i in range(1, len(a)):
    actual = a[i]
    j = i -1
    desplazamientos = 0
    while j >= 0 and a[j] > actual:
        a[j + 1] = a[j]
        j -= 1
        desplazamientos +=1
    a[j + 1] = actual

    print(f"i = {i}, actual={actual}, desplazamientos={desplazamientos}, arreglo={a}")

print("ordenado", a)



