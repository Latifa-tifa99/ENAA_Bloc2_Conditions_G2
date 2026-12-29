print ("==== Bonus facture d'eau ====")

v = float(input("donner le volume en m³ :"))
if v < 0:
    print("Error: volume doit etre >0!!!")
else:
    prix = 0
    if v <= 6:
        prix = v * 2
    elif v <= 20:
        prix = 6 * 2 + (v - 6) * 5
    else:
        prix = 6 * 2 + 14 * 5 + (v - 20) * 8

    print(f"Volume en m³ :{v} \n A payer : {prix} DH")
 