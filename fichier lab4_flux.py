#seuil = 10  # note minimale pour être admis

#try:
    #note = float(input("Entrez la note de l'étudiant : "))
#except ValueError:
    #print("Saisie invalide.")
    #exit(1)

#if note >= seuil:
    #print("Admis")
#else:
    #print("Refusé")
# lab4_flux.py
# Programme d'évaluation des notes d'étudiants

# lab4_flux.py
# Programme d'évaluation des notes d'étudiants

# lab4_flux.py - Version avec choix du système
# lab4_flux.py
print(" Système d'évaluation des notes ")
print("1. Système sur 20 points")
print("2. Système sur 100 points")

try:
    choix = int(input("Choisir le système de notation (1 ou 2) : "))
    
    if choix == 1:
        systeme = 20
        seuil_admission = 10
        seuil_mention_bien = 14
        seuil_mention_tres_bien = 16
        seuil_rattrapage = 8
    elif choix == 2:
        systeme = 100
        seuil_admission = 50
        seuil_mention_bien = 70
        seuil_mention_tres_bien = 80
        seuil_rattrapage = 40
    else:
        print("Choix invalide. Utilisation du système sur 20 par défaut.")
        systeme = 20
        seuil_admission = 10
        seuil_mention_bien = 14
        seuil_mention_tres_bien = 16
        seuil_rattrapage = 8
    
    print(f"\nSystème de notation sur {systeme} points")
    
    note = float(input(f"Entrez la note de l'étudiant (0-{systeme}) : "))
    
    if note < 0 or note > systeme:
        print(f"Erreur : La note doit être comprise entre 0 et {systeme}")
        exit(1)
    
    if note >= seuil_mention_tres_bien:
        print(f" Admis avec mention Très Bien ({note:.1f}/{systeme})")
    elif note >= seuil_mention_bien:
        print(f" Admis avec mention Bien ({note:.1f}/{systeme})")
    elif note >= seuil_admission:
        print(f" Admis ({note:.1f}/{systeme})")
    elif note >= seuil_rattrapage:
        print(f" Rattrapage nécessaire ({note:.1f}/{systeme})")
    else:
        print(f" Refusé ({note:.1f}/{systeme})")
        
except ValueError:
    print("Erreur : Veuillez entrer des nombres valides.")