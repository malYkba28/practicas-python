# Ejercicio 8.1 Mis materias
# Crea una lista con 4 materias que estés cursando o hayas cursado.
# Imprime la primera y la última usando índices.
# Imprime cuántas materias hay con len().
# Agrega una materia nueva con .append() e imprime la lista completa.
# Cambia la segunda materia por otra e imprime la lista otra vez.
# Recorre la lista con un for e imprime cada materia con su número
materias = ["Deep Learning","Sistemas de optimizacion inteligente","Calculo Multivariable","Ingles 4"]
print(f"Primera: {materias[0]}") #siempre empieza en 0
print(f"Ultima: {materias[-1]}") #ultima
print(f"Total de materias: {len(materias)}") #cuantas son
materias.append("Tutoria") #agregar una nueva
print(materias)
materias[1] = "Metodologia No Code"
print(materias)
numero = 1
for materia in materias:
    print(f"{numero}. {materia}")
    numero += 1