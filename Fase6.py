#Crear una matriz con 4 recursos, registrando las horas trabajadascada día
#[ Nombre recurso, Lunes, Martes, Miércoles, Jueves, Viernes]

matriz_horas=[
[ "Camila",10, 8, 8, 8, 7],
[ "Diego",8, 8, 7, 7, 6],
[ "Sofía",10, 8, 8, 10, 8],
[ "Mateo",6, 6, 7, 7, 8]    
]
for fila in matriz_horas:
    nombre = fila[0]
    horas = fila[1:]
    suma_total_horas_semanales = sum(horas) 
def clasificar_jornada(total_horas: float) -> str:
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"

print("Matriz de horas trabajadas:")
for fila in matriz_horas:
    print(f"{fila[0]}, {sum(fila[1:])}, {clasificar_jornada(sum(fila[1:]))}, ")
    
