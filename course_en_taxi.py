print("==== Course en taxi ====")
prix_au_compteur = int(input("donner le prix au compteur ::"))
heure = int(input("donner l'heure (0 à 23) ::"))

if (prix_au_compteur < 0 or heure > 23 or heure < 0):
    print("Valeurs invalides : le doit etre inférieure à 0 et l'heure entre 0 et 23")
else:
    if (heure < 6  or heure >= 20) :
        a_payer = prix_au_compteur * 1.5
        print (f"à payer : {a_payer:.2f} DH")
    else:
        a_payer = prix_au_compteur 
        print(f"à payer : {a_payer:.2f} DH")
