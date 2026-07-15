censo_2017 = {
    14: {"nombre_region": "Los Rios", "superficie": 18429, "habitantes": 404432},
    12: {"nombre_region": "Magallanes y Antartica Chilena", "superficie": 1382291, "habitantes": 166533},
}
#B)
for region_id, datos in censo_2017.items():
    densidad = datos["habitantes"] / datos["superficie"]
    print(f"{region_id} {datos['nombre_region']}: {densidad:.2f}")
#C)
comuna12=["rio bueno","la union","paillaco"]
comuna14=["cabo de hornos","puerto williams","porvenir"]
#
censo_2017[12]["capital"] = "valdivia"
censo_2017[14]["capital"] = "punta arenas"
#
censo_2017[14]["comunas"] = (comuna14)
censo_2017[12]["comunas"] = (comuna12)
#
censo_2017[14]["latitud"] = (-39.2)
censo_2017[14]["longitud"] = (-70.5)
censo_2017[12]["latitud"] = (-32.34)
censo_2017[12]["longitud"] = (-75.23)
#
censo_2017[14]["zona_exclusiva"] = "urbana"
censo_2017[12]["zona_exclusiva"] = "fronteriza"
#D
print(censo_2017.values())
#E
while True:
    opcion = input("Ingrese el ID de la región para consultar sus comunas (12 o 14), o (salir) o (0) para terminar: ")
    if opcion.lower() in {"salir", "0"}:
        print("usted ah salido")
        break
    if not opcion.isdigit():
        print("comuna invalida. Ingrese 12, 14 , salir o 0.")
        continue
    region_id = int(opcion)
    if region_id in censo_2017:
        comunas = censo_2017[region_id].get("comunas", [])
        print(f"Región {region_id} ({censo_2017[region_id]['nombre_region']}): {', '.join(comunas)}")
    else:
        print("ID no válido. Elija 12 o 14.")
#Fs