print ("=== Signe d'un produit ===")

nombre1 = float(input("saisie le premier nombre : "))
nombre2 = float(input("saisie le deuxième nombre :"))

if (nombre1 == 0 or nombre2 == 0):
    print(f"Premier nombre : {nombre1} \n Douxième nombre : {nombre2} \n Produit null")
elif ((nombre1 > 0 and nombre2 > 0) or (nombre1 < 0 and nombre2 < 0)):
    print(f"Premier nombre : {nombre1} \n Douxième nombre : {nombre2} \n Produit positif")
else:
    print(f"Premier nombre : {nombre1} \n Douxième nombre : {nombre2} \n Produit négatif")

