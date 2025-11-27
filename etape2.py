#mot_cle = "stop"
#message = ""

#while message.lower() != mot_cle:
    #message = input("Tapez un message (ou 'stop' pour quitter) : ")
    #if message.lower() != mot_cle:
        #print(f"Vous avez saisi : {message}")

#print("Boucle terminée, mot-clé détecté.")



mot_cle = "stop"

print("Tapez des messages ('stop' pour arrêter)")

while True:
    message = input("Message : ")
    
    if message.lower() == mot_cle:
        break  
    elif message == "":
        print("Message vide, ignore...")
    else:
        print(f"Vous avez dit : {message}")

print("Rien !")