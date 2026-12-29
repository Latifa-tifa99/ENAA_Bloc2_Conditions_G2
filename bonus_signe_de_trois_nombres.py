a = float(input("donner le premier nombre :"))
b = float(input("donner le deuxième nombre :"))
c = float(input("donner le troisième nombre :"))

if (a == 0 or b ==0 or c ==0):
    print(f"a : {a} \n b : {b} \n c : {c} \n Null")
else:
    nb_negatifs = 0

    if a < 0:
        nb_negatifs += 1
    if b < 0:
        nb_negatifs += 1
    if c < 0:
        nb_negatifs += 1
    if nb_negatifs % 2 == 0:
        print(f"a : {a} \n b : {b} \n c : {c} \n Positif")   
    else:
        print(f"a : {a} \n b : {b} \n c : {c} \n Négatif")
