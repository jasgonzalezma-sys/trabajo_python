import csv
 
def CalcularPuntos(equipo):
    puntos = equipo["ganados"] * 3 + equipo["empatados"] 
    return puntos
 

def liderTabla(equipos):
    lider = equipos[0]
    for equipo in equipos:
        if CalcularPuntos(equipo) > CalcularPuntos(lider):
            lider = equipo
    return lider
 

dictEquipos = {}
with open("equiposChampions.csv", "r") as archivo:
    lector = csv.DictReader(archivo)
    for fila in lector:
        dictEquipos[fila["equipo"]] = {
            "ganados":      int(fila["ganados"]),
            "empatados":    int(fila["empatados"]),
            "perdidos":     int(fila["perdidos"]),
            "goles_favor":  int(fila["goles_favor"]),
            "goles_contra": int(fila["goles_contra"])
        }
 

equipos = []
for nombre, datos in dictEquipos.items():
    equipo = {
        "equipo":       nombre,
        "ganados":      datos["ganados"],
        "empatados":    datos["empatados"],
        "perdidos":     datos["perdidos"],
        "goles_favor":  datos["goles_favor"],
        "goles_contra": datos["goles_contra"]
    }
    equipos.append(equipo)
 

for equipo in equipos:
    equipo["puntos"]           = CalcularPuntos(equipo)
    equipo["diferencia_goles"] = equipo["goles_favor"] - equipo["goles_contra"]
 
lider = liderTabla(equipos)
print("=== LÍDER DE LA TABLA ===")
print("Equipo:   ", lider["equipo"])
print("Puntos:   ", lider["puntos"])
print("Ganados:  ", lider["ganados"])
print("Empatados:", lider["empatados"])
print("Perdidos: ", lider["perdidos"])
 
equipos_ordenados = []
for equipo in equipos:
    equipos_ordenados.append(equipo)
 
for i in range(len(equipos_ordenados)):
    for j in range(len(equipos_ordenados) - 1 - i):
        if equipos_ordenados[j]["puntos"] < equipos_ordenados[j + 1]["puntos"]:
            temp = equipos_ordenados[j]
            equipos_ordenados[j] = equipos_ordenados[j + 1]
            equipos_ordenados[j + 1] = temp
 

posicion = 1
for equipo in equipos_ordenados:
    equipo["posicion"] = posicion
    posicion += 1
 

with open("championsSalida1.csv", "w", newline="") as archivo:
    escritor = csv.writer(archivo)
 
    escritor.writerow([
        "posicion", "equipo", "ganados", "empatados", "perdidos",
        "goles_favor", "goles_contra", "puntos", "diferencia_goles"
    ])
 
    for equipo in equipos_ordenados:
        escritor.writerow([
            equipo["posicion"],
            equipo["equipo"],
            equipo["ganados"],
            equipo["empatados"],
            equipo["perdidos"],
            equipo["goles_favor"],
            equipo["goles_contra"],
            equipo["puntos"],
            equipo["diferencia_goles"]
        ])
 
print("\nArchivo 'championsSalida1.csv' generado correctamente.")