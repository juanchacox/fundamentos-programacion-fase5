Fundamentos de Programación - Fase 5
Problema 5: Cálculo y clasificación de horas semanales
Este repositorio contiene el desarrollo del Problema 5 de la Fase 5 del curso Fundamentos de Programación de la UNAD.

El objetivo del ejercicio es aplicar los conocimientos aprendidos durante el curso, principalmente el uso de matrices, funciones, ciclos y estructuras condicionales en Python.

Descripción del problema
El programa trabaja con una matriz que contiene el nombre de cada recurso y las horas trabajadas de lunes a viernes.

Con esta información se calcula el total de horas trabajadas durante la semana y se clasifica la jornada de la siguiente manera:

Si trabaja más de 40 horas: Sobretiempo.
Si trabaja 40 horas o menos: Horario estándar.
Cada registro de la matriz tiene la siguiente estructura:

[Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

Por ejemplo:

["Ana", 8, 8, 8, 8, 8]

Funcionamiento
Para organizar el programa utilicé tres funciones:

calcular_horas_semanales()
Recorre las horas trabajadas de lunes a viernes y realiza la suma para obtener el total semanal.

clasificar_jornada()
Recibe el total de horas y determina si corresponde a Sobretiempo o a Horario estándar.

generar_informe()
Recorre los recursos almacenados en la matriz y muestra el nombre, las horas trabajadas, el total semanal y su clasificación.

Pruebas realizadas
Para comprobar el funcionamiento del programa realicé pruebas con diferentes cantidades de horas:

0 horas → Horario estándar.
37 horas → Horario estándar.
40 horas → Horario estándar.
41 horas → Sobretiempo.
43 horas → Sobretiempo.
48 horas → Sobretiempo.
Estas pruebas permitieron comprobar especialmente el límite de 40 horas y verificar que la clasificación funciona correctamente.

Archivo del programa
Problema_05_Juan_Pablo_Pedraza.py

Ejecución
El programa se puede ejecutar utilizando:

python Problema_05_Juan_Pablo_Pedraza.py
