
def evaluer_mention(moyenne):
    if moyenne >= 16:
        return "Excellente"
    elif moyenne >= 14:
        return "Très bien"
    elif moyenne >= 12:
        return "Bien"
    elif moyenne >= 10:
        return "Passable"
    else:
        return "Insuffisante"

seuil = 10
notes = []

print(" Saisie des notes avec statistiques ")

while True:
    entree = input("Note ou 'stop' : ").strip()
    
    if entree.lower() == "stop":
        if len(notes) == 0:
            print("Aucune note saisie")
            exit()
        break
    
    try:
        note = float(entree)
        if note < 0 or note > 20:
            print(" Note doit être entre 0 et 20")
            continue
        notes.append(note)
        print(f" Ajoutée : {note}")
    except ValueError:
        print(" Nombre invalide")
        continue


moyenne = sum(notes) / len(notes) if notes else 0
admis = sum(1 for note in notes if note >= seuil)
pourcentage_admis = (admis / len(notes)) * 100 if notes else 0


print(f"\n STATISTIQUES ")
print(f"Nombre d'étudiants : {len(notes)}")
print(f"Moyenne générale : {moyenne:.2f}/20")
print(f"Mention globale : {evaluer_mention(moyenne)}")
print(f"Taux d'admission : {pourcentage_admis:.1f}% ({admis}/{len(notes)})")

print(f"\n RÉSULTATS INDIVIDUELS ")
for index, note in enumerate(notes, start=1):
    statut = "ADMIS" if note >= seuil else "REFUSÉ"
    print(f"Étudiant {index:2d} : {note:5.1f}/20 → {statut}")