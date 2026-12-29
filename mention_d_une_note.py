print("==== Mention d'une note ====")

note = float(input("saisire la note :"))

if ((note < 0) or (note > 20) ):
    print ("note invalide !!")
elif (note < 10) :
    print("Non admis")
elif (note < 12):
    print("Passable")
elif (note < 14):
    print("Assez bien")
elif(note < 16):
    print("Bien")
else:
    print("Très bien")