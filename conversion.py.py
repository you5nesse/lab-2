
print("1: conversion de celsius en Fahrenheit et kelvin ")
print("2: conversion de Fahrenheit en  Celsius et kelvin ")
choix = int (input("donner votre choix"))
if choix == 1:
 C = float(input("donner une valeur de temperateur en Celsius"))
 F = C * 9/5 + 32
 K = C + 273.15
 print(f"{C}°C={F}°F={K}°K")
elif choix == 2:
 F = float(input("donner une valeur de temperateur en Fahrenheit"))
 C =(F - 32) * 5/9
 K = C + 273.15
 print(f"{C}°C={F}°F={K}°K")
