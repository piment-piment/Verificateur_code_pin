code = ["0000", "1111", "2222", "3333", "4444", "5555", "6666", "7777", "8888", "9999"]
test = "1212"


for i in range(10000):
    suite = str(i).zfill(4)
    if suite == test:
        if test[0] == test[1] or test[1] == test[2] or test[2] == test[3]:
            print(f"Votre code {test} a des chiffres identiques côte à côte, veuillez le changer !")
        if test[:2] == test[2:]:
            print(f"Votre code {test} possède une suite de nombres répétée, veuillez le changer !")   
if test in code:
    print(f"Veuillez changer votre code {test}, en le rendant plus sécurisé !")
