#17 de octubre de 2025
#Este script es para arreglar el desfase que hay en los
#subtitulos de la pelicula de Mamma Mia (Por que hago esto?)
#Lo hago por diversion jeje.
#lo termine (con resultado satisfactorio) el 26 de octubre de 2025
import re
 
 
patron_numeros = r'\d+\:\d+\:\d+\,\d+' 
 
""" 
La explicacion de lo de arriba es que busca el patron siguiente:
\b es para fijar el limite de palabra es decir que no capture "error404" solo numeros. Pero en este script no se ocupa.
r = es que agarra los datos crudos (raw string) para evitar los conflictos con la secuencia de escape de python
Conflicto con Expresiones Regulares: Las expresiones regulares (como las que usamos en la librería re) 
también usan la barra invertida (\) para sus propios caracteres especiales (como \d para dígitos o \b para límites de palabra).
\d+ = es para buscar el digito entero 
\: es para capturar los dos puntos
 
"""
fixed = ()
def ajuste(hour, minut, seg):
    ajusteSeg = (int(seg) - 4) % 60 # Aqui regresamos los segundos 4 segundos para ajustar
                                # y hacemos el modulo de 60 para no sobrepasar los minutos 
    recidual = int(seg) - 4
    if recidual < 0:
        ajusteMin = int(minut) - 1
    else:
        ajusteMin = str(minut)
    if len(str(ajusteSeg)) == 1: #Verificamos que sea de 2 digitos: "2 --> 02"
        ajusteSeg = "0" + str(ajusteSeg) 
    if int(ajusteMin) < 0:
        ajusteMin = "59" # TODO: Arregla esto :(
        hour = "00"
    if len(str(ajusteMin)) == 1:
        ajusteMin = "0" + str(ajusteMin)
    return hour, str(ajusteMin), str(ajusteSeg)
 
with open("Mammamia.srt", "r") as file: #Abrimos el archivo y se guarda en una variable llamada file 
    with open("enjoy.txt", "w") as f:
        for line in file: #Por cada linea en la variable que tiene guardados los datos
            num_found = re.findall(patron_numeros, line) #Devuelve lista con todas las coincidencias del patron_numeros en line 
            if num_found: #Si encuentra que existe la lista num_found...
                first = num_found[0]
                second = num_found[1]
                fixed1 = ajuste(first[0:2], first[3:5], first[6:8])#Enviamos a la funcion hora, minutos y segundos de donde empieza el subtitulo
                fixed2 = ajuste(second[0:2], second[3:5], second[6:8]) #Envia a la funcion hora minutos y segundos de donde acaba el subtitulo
                f.write(fixed1[0] + ":" + fixed1[1] + ":" + fixed1[2] + first[8:12] + " --> " + fixed2[0] + ":" + fixed2[1] + ":" + fixed2[2] + second[8:12] + "\n") # Esto escribe en el archivo enjoy.txt los subtitulos arreglados weee ;-) 
            else: 
                f.write(line) #Esto escribe en el archivo enjoy.txt las lineas que no tienen el patron buscado.
