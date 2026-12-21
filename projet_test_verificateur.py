import random
liste_noir = ['admin', 'wzerty123', 'password1', 'motdepasse1', 'abc123', 'qzerty', '123456789', '11111', '22222', '33333',\
                '44444', '55555', '66666', '77777', '88888', '99999', 'password', 'azerty' ]

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm'\
            'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

alphabet_upper = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M'\
            'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

chiffres = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

caractere_spe = ['*', '+', '&', '?', '!', '@', '#', '-', '§', ':', '$', ';', '€', '%', '/']

tout = alphabet + caractere_spe + chiffres

liste_numero = [2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 15]

def generateur_mot_de_passe(chiffres, alphabet, caractere_spe, tout, alphabet_upper, liste_numero):
    mot_de_passe = [random.choice(tout)]
    numero = random.choice(liste_numero)
    for i in range(15):
        if len(mot_de_passe) == numero:
            mot_de_passe.append(random.choice(caractere_spe))
        elif mot_de_passe[-1] in alphabet or mot_de_passe[-1] in alphabet_upper:
            mot_de_passe.append(random.choice(chiffres))
        elif mot_de_passe[-1] in chiffres or mot_de_passe[-1] in caractere_spe:
            liste_choisie = random.choice([alphabet, alphabet_upper])
            lettre = random.choice(liste_choisie)
            mot_de_passe.append(lettre) 
    print("".join(mot_de_passe))
    print(len(mot_de_passe)) 

generateur_mot_de_passe(chiffres, alphabet, caractere_spe, tout, alphabet_upper, liste_numero)

def new_passe(alphabet, alphabet_upper, chiffres, caractere_spe, liste_noir):
    print("Tu dois créer un mot de passe de 12 caractères au minimum, avec des lettres minuscules et majuscules des chiffres et des caractères spéciaux !" '\n'
    "A toi de jouer !")
    lettre_maj = False
    lettre_min = False
    chiffre = False
    caract_spe = False
    taille = True
    suite_previsible = True
    while lettre_maj == False or lettre_min == False or chiffre == False or caract_spe == False or suite_previsible == False or taille == False:
        mot = input()
        lettre_maj = False
        lettre_min = False
        chiffre = False
        caract_spe = False
        taille = True
        suite_previsible = True
        for i in mot:
            if i in alphabet_upper:
                lettre_maj = True
            elif i in alphabet:
                lettre_min = True
            elif i in chiffres:
                chiffre = True
            elif i in caractere_spe:
                caract_spe = True
        if len(mot) < 12:
            taille = False
        for p in liste_noir:
            if p in mot:
                suite_previsible = False
        if lettre_min == False:
            print("Ajoute au minimum une lettre en minuscule.")
        if lettre_maj == False:
            print("Ajoute au minimum une lettre majuscule.")
        if chiffre == False:
            print("Ajoute au moins un chiffre.")
        if caract_spe == False:
            print("Il manque au moins un caractère spécial.")
        if taille == False:
            print("Mot de passe trop court.")
        if suite_previsible == False:
            print("A mince, tu viens d'écrire dans ton mot de passe un ou plusieurs élément(s) qui" \
            " sont dans la liste noir des mots de passe les plus utilisés... \nChange le immédiatement !")
    if len(mot) == 12:
        print(f"Mot de passe correct, et tout juste 12 caractères, {mot} !")
    if len(mot) >= 14:
        print(f"Mot de passe renforcé, tu as {len(mot)} caractères !")
    return

new_passe(alphabet, alphabet_upper, chiffres, caractere_spe, liste_noir)
