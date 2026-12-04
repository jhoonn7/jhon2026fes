###
# EXERCICIS (funcions)
###

# Exercici 1: Funció de salutació
# Crea una funció saludar_a(nom, salutacio="Hola") que imprimeixi la salutació seguida del nom.
# Prova-la amb i sense el segon argument.

def saludar_a(nom, salutacio = "Hola"):
    print(f"{salutacio} {nom}.")
saludar_a("Jhon")
saludar_a("Jhon","Bon dia")

# Exercici 2: Parell o senar
# Crea una funció es_parell(numero) que retorni True si el número és parell i False si no ho és.

def es_parell(numero):
    if(numero % 2 == 0):
        return True
    else:
        return False
numero = int(input("Introdueix un numero"))
resultat = es_parell(numero)
print(resultat)


# Exercici 3: Mitjana d'una llista
# Crea una funció mitjana(numeros) que rebi una llista de números i en retorni la mitjana.
# Fes servir un bucle for.

def mitjana(numeros):
    suma = 0 
    for numero in numeros:
        suma = suma + numero
    mitjana = suma / len(numeros)
    return mitjana

llista = [10,20,5,15,20]
mitjanadef = mitjana(llista)
print(mitjanadef)

# Exercici 4: Suma amb *args
# Crea una funció sumar_tot(*args) que retorni la suma de tots els números rebuts.
# Prova-la amb 2, 5 i 10 arguments.

def sumar_tot(*args):
    suma = 0
    for numero in args:
        suma = suma + numero
    return suma

print(sumar_tot(2,5))
print(sumar_tot(1,2,3,4,5))
print(sumar_tot(1,2,3,4,5,5,6,7,8,9,10))


# Exercici 5: Taula de multiplicar
# Crea una funció taula_multiplicar(numero, limit=10) que imprimeixi la taula de multiplicar
# del número fins al límit indicat, fent servir range().

def taula_multiplicar(numero,limit =10):
    for index in range(limit + 1):
        print(f"{numero} x {index} = {numero * index}")

taula_multiplicar(5)
taula_multiplicar(3,12)

# Exercici 6: Informació amb **kwargs
# Crea una funció mostrar_perfil(**kwargs) que imprimeixi cada parella clau: valor.
# Crida-la amb les dades d'un estudiant (nom, edat, grau).

def mostrar_perfil(**kwargs):
    for clau, valor in kwargs.items():
        print(f"{clau}: {valor}")
    
mostrar_perfil(nom="Jhon",edat=19,grau="2n Telecomunicacions")


# Exercici 7: Reconvertir exercicis anteriors
# Torna a l'exercici del factorial (while) i del màxim d'una llista (for)
# i converteix-los en funcions que retornin el resultat.

def factorial(numero):
    resultat = 1
    while numero > 0:
        resultat = resultat * numero
        numero -=1
    return resultat

print(factorial(5))


def maxim(llista):
    maxim = llista[0]
    for index in llista:
        if index > maxim:
            maxim = index
    return maxim


# Exercici 8: Comptar vocals
# Crea una funció comptar_vocals(text) que rebi una cadena de text i retorni quantes vocals
# (a, e, i, o, u) conté. Ha de funcionar tant amb majúscules com amb minúscules.


def comptar_vocals(text):
    vocals = 0
    for lletra in text:
        lletra = lletra.lower()
        if lletra == "a" or lletra == "e" or lletra == "i" or lletra == "o" or lletra == "u":
            vocals +=1
    return vocals


# Exercici 9: Retorn múltiple (mínim i màxim)
# Crea una funció minim_i_maxim(numeros) que rebi una llista de números i retorni tant el valor
# mínim com el valor màxim alhora. Desempaqueta el resultat en dues variables.

def minim_i_maxim(numeros):
    maxim = numeros[0]
    minim = numeros[0]
    for index in numeros:
        if index > maxim:
            maxim = index
        elif index < minim:
            minim = index
    return minim,maxim

llista = [10, 25, 4, 80, 15]

minim, maxim = minim_i_maxim(llista)

print(minim)
print(maxim)



# Exercici 10: Palíndrom
# Crea una funció es_palindrom(text) que retorni True si una paraula es llegeix igual d'esquerra a dreta
# que de dreta a esquerra (ignorant majúscules i minúscules), i False en cas contrari.

def es_palindrom(text):
    text = text.lower()
    text_invertit = text[::-1]

    if text == text_invertit:
        return True
    else:
        return False
