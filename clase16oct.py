# COMENTARIOS ------------------------------------
# Esto es un comentario de una sola linea
'''Esto es un comentario de una sola linea'''
'''
Esto 
es 
un 
comentario
de varias
lineas
'''
# MOSTRAR POR CONSOLA ---------------------------------
# console.log(); 
print('Hola mundo')

# VARIABLES Y TIPOS DE DATO -----------------------------

# JS: var(desaconcejado su uso), let, const(constantes)

nombre = 'Juan'     # Tipo de dato String
edad = 25           # Tipo de dato integer
altura = 1.72       # Tipo de dato double
estudia = True      # Tipo de dato boolean
trabaja = False

# Listas > > > En JS son arreglos
frutas = [ 'manzana', 'banana', 'naranja' ]

# Tuplas (inmutables) > > > Explicación rápita: una constante en forma de lista
cordenadas = (10, 20)   # Este es el que no está en JS

# Diccionarios (clave - valor) > > > en JS son los Objetos
persona = {
    'nombre': 'Ana',
    'edad': 26,
    'altura': 1.6,
}

# OPERADORES ARITMETICOS ----------------------------------------------

a = 10
b = 3

suma = a + b
print(suma)

resta = a - b
print(resta)

multiplicacion = a * b
print(multiplicacion)

division = a / b
print(division)

division_entera = a // b 
print(division_entera)

modulo = a % b
print(modulo)

potencia = a ** b
print(potencia)

# COMPARACIONES -------------------------------------------
x = 5
y = 10

igual = x == y
print(igual)

diferente = x != y
print(diferente)

mayor = x > y
print(mayor)

menor = x < y
print(menor)

# ESTRUCTURAS DE CONTROL ----------------------------------
# Estructura condicional: if / elif / else
edad = 15

if edad >= 18:                   # if (edad >= 18) {
    print('Es mayor de edad')    #    console.log('Es mayor de edad');
else:                            # } else {                                
    print('Es menor de edad')    #    console.log('Es menor de edad');
                                 # }

if edad >= 18:
    print('Es adulto')
elif edad >= 13:
    print('Es adolescente')
else:
    print('Es niño')

# Estructura iterativa (bucle): for / while

for i in range(5):
    print(i)

contador = 0
while contador < 5:
    print(contador)
    contador += 1

# FUNCIONES -----------------------------------------------

def saludar(nombre):
    return f'Hola {nombre}'   # En JS: return `Hola ${nombre}`;

saludo = saludar('Padro')     # En JS: let saludo = saludar('Pedro');
print(saludo)                 # En JS: console.log(saludo);

def calculo_de_area(base, altura=10):   # En Python los parametros que toman valores por defecto VAN A LO ULTIMO!!!
    return base * altura

res = calculo_de_area(5)
print(res)

res = calculo_de_area(2, 5)
print(res)

# LISTAS (JS: Arreglos) ---------------------------------------------

numeros = [1, 2, 3, 4, 5]

primer_num = numeros[0] # Accediendo al primer numero de la lista  JS: primNro = numeros[0];
print(primer_num)

ultimo_num = numeros[-1] # Accedo al último numero de la lista   JS: ultimoNro = numeros[numeros.length - 1];
print(ultimo_num)

numeros.append(6)  # Insertar numero en la lista
print(numeros)

sub_lista = numeros[1:4] # Corta la lista, el primer nro (1) lo toma, el segundo nro (4) no lo toma
print(sub_lista)

# DICCIONARIOS (JS: Objetos) ---------------------------------------------

estudiante = {
    'nombre': 'Laura',
    'edad': 20,
    'cursos': [
        'Programación', 
        'Lógica',
        ]
}

print(estudiante['nombre'])       # JS: console.log(estudiante.nombre);
print(estudiante.get('edad'))
print(estudiante['cursos'][1])    # JS: console.log(estudiante.cursos[1]);

estudiante['edad'] = 22         # JS: estudiante.edad = 22;
print(estudiante['edad']) 

estudiante['ciudad'] = 'Mendoza'  # JS: estudiante.ciudad = 'Mendoza';
print(estudiante)
