#seuil = 10
#notes = []

#while True:
    #entree = input("Entrez une note ou 'stop' : ").strip()
    #if entree.lower() == "stop":
        #break
    #try:
        #note = float(entree)
        #notes.append(note)
    #except ValueError:
        #print("Valeur incorrecte, merci d'entrer un nombre.")

#for index, note in enumerate(notes, start=1):
    #statut = "Admis" if note >= seuil else "Refusé"
    #print(f"Étudiant {index} : note {note} → {statut}")


# Version simplifiée
seuil = 10
notes = []

print("Saisie des notes ('stop' pour finir)")

while True:
    entree = input("Note : ").strip()
    if entree.lower() == "stop":
        break
    try:
        note = float(entree)
        notes.append(note)
    except:
        print("Nombre invalide")

print("\nRésultats :")
for i, note in enumerate(notes, 1):
    if note >= seuil:
        print(f"Étudiant {i} : {note} → Admis")
    else:
        print(f"Étudiant {i} : {note} → Refusé")