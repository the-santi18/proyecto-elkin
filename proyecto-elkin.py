import random

estadisticas = {} 

equipos = [] 

pocicion = 1 

continente = input("Ingrese el continente de la liga: ")
print(f"Contienete de la liga: {continente.upper()}")
print("-----------------------------------")

pais = input("Ingrese el pais de la liga: ")
print(f"Pais de la liga: {pais.upper()}")
print("-----------------------------------")

liga = input("Ingrese el nombre de la liga: ")
print(f"Nombre de la liga: {liga.upper()}")
print("-----------------------------------")

cantidad = int(input("¿Cuántos equipos jugarán la liga?: "))



for i in range(cantidad):
    nombre = input(f"Ingresa el nombre del equipo #{i+1}: ")
    print(nombre.upper())
    print("-----------------------------------")
    equipos.append(nombre)
 

for i in range(len(equipos)):
    for j in range(i + 1, len(equipos)):
        print(f"Partido: {equipos[i].upper()} vs {equipos[j].upper()}")
    
        goles1 = random.randint(0, 6)
        goles2 = random.randint(0, 6)
        
        estadisticas[equipos[i]]["gf"] += goles1
        estadisticas[equipos[i]]["gc"] += goles2
        estadisticas[equipos[j]]["gf"] += goles2
        estadisticas[equipos[j]]["gc"] += goles1
        
        estadisticas[equipos[i]]["jugados"] += 1
        estadisticas[equipos[j]]["jugados"] += 1

        if goles1 > goles2:
            estadisticas[equipos[i]]["victorias"] += 1
            estadisticas[equipos[i]]["puntos"] += 3
            estadisticas[equipos[j]]["derrotas"] += 1
        elif goles2 > goles1:
            estadisticas[equipos[j]]["victorias"] += 1
            estadisticas[equipos[j]]["puntos"] += 3
            estadisticas[equipos[i]]["derrotas"] += 1
        else:
            estadisticas[equipos[i]]["empates"] += 1
            estadisticas[equipos[j]]["empates"] += 1
            estadisticas[equipos[i]]["puntos"] += 1
            estadisticas[equipos[j]]["puntos"] += 1
            
        estadisticas[equipos[i]]["dg"] = estadisticas[equipos[i]]["gf"] - estadisticas[equipos[i]]["gc"]
        estadisticas[equipos[j]]["dg"] = estadisticas[equipos[j]]["gf"] - estadisticas[equipos[j]]["gc"]
            
        print(f"Resultado: {goles1} - {goles2}")
        print("-----------------------------------")
        
         
equipos_ordenados = sorted(
    equipos,
    key = lambda e: estadisticas[e]["puntos"],
    reverse = True
) 
        

print("\n================================== TABLA FINAL ================================")
print("EQUIPO\t\t  PJ\t  PTS\t  VIC\t  EMP\t  DER\t  GF\t  GC\t  DG")
print("-------------------------------------------------------------------------------")

for equipo in equipos_ordenados:
    e = estadisticas[equipo]
    print(f"{pocicion:2d}. {equipo.upper():15s}{e['jugados']:3d} \t{e['puntos']:3d}\t{e['victorias']:3d}\t{e['empates']:3d}\t{e['derrotas']:3d}\t{e['gf']:3d}\t{e['gc']:3d}\t{e['dg']:3d}")
    print("-------------------------------------------------------------------------------")
    pocicion += 1
    

   
    
    