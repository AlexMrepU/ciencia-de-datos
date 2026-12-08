"""Genera resenas.csv: reseñas sintéticas de cafeterías para la práctica de MapReduce."""
import csv, random, datetime
random.seed(2026)
CAF = {"La Esquina": 0.8, "Dulce Pan": 0.2, "Aroma Andino": 0.6, "Café del Parque": 0.4,
       "Tostadores del Centro": 0.9, "El Rincón Dorado": -0.2, "Sabor de Casa": 0.3, "Punto Café": -0.5}
CIU = ["Ambato", "Latacunga", "Riobamba", "Píllaro", "Baños"]
SEG = {  # (texto, puntaje)
 "producto": [("buen café",1),("excelente café",2),("café fuerte",1),("café aguado",-1),("café frío",-2),("pan fresco",1),
              ("pan caliente",1),("pan duro",-1),("dulces deliciosos",2),("empanadas sabrosas",1),("humitas ricas",1),
              ("chocolate caliente",1),("jugo natural",1),("sánduche completo",1),("torta seca",-1)],
 "servicio": [("atención amable",1),("servicio rápido",1),("servicio lento",-1),("meseros atentos",1),
              ("atención descuidada",-2),("espera larga",-1),("pedido equivocado",-2)],
 "lugar": [("lugar acogedor",1),("local pequeño",0),("ambiente tranquilo",1),("mucho ruido",-1),("buena música",1),
           ("vista bonita",1),("mesas sucias",-2),("baños limpios",1)],
 "precio": [("precio justo",1),("algo caro",-1),("muy barato",1),("precios altos",-1),("buena promoción",1)]}
CON = [" y ", " y ", " pero ", " con ", " y también "]
ini, fin = datetime.date(2025,1,1), datetime.date(2026,11,30)
with open("resenas.csv","w",newline="",encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["id","cafeteria","ciudad","fecha","estrellas","gasto","texto"])
    for i in range(1, 60001):
        caf = random.choice(list(CAF)); cats = random.sample(list(SEG), random.randint(2,4))
        partes = [random.choice(SEG[c]) for c in cats]
        texto = partes[0][0]
        for p in partes[1:]: texto += random.choice(CON) + p[0]
        punt = sum(p[1] for p in partes) + CAF[caf] + random.gauss(0, 1)
        estrellas = max(1, min(5, round(3 + punt * 0.7)))
        fecha = ini + datetime.timedelta(days=random.randint(0, (fin-ini).days))
        gasto = round(max(1.0, random.gauss(4.5, 2.0) + (1.5 if "Tostadores" in caf else 0)), 2)
        w.writerow([i, caf, random.choice(CIU), fecha.isoformat(), estrellas, gasto, texto.capitalize()])
print("ok")
