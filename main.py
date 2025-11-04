from dotenv import load_dotenv
import os
from datetime import datetime
import random

class TP_Python():
    def un(self, number):
        array = []
        for i in range(number):
            array.append(i)

        return array, sum(array)
    
    def deux(self, nom, prenom, annee_naissance):
        return nom, prenom, (int(datetime.now().year) - int(annee_naissance))
    
    def trois(self, number):
        for i in range(10):
            print(f"{number}x{i}={number*i}")

        return "[DONE.]"
    
    def quatre(self, h, w):
        for i in range(h):
            print("*"*w)
        return "[DONE.]"
    
    def cinq(self):
        min_value = int(os.getenv("min_value"))
        max_value = int(os.getenv("max_value"))
        r_num = random.randint(min_value, max_value)
        
        user_value = ""
        tries = 1
        max_tries = int(os.getenv("max_tries"))

        print(f"Vous avez {max_tries} tentatives pour trouver le nombre mistere entre {min_value} et {max_value}")

        while r_num != user_value and tries <= max_tries:
            user_value = int(input(f"Essai numero {tries} (trouvez le nombre mistere entre {min_value} et {max_value}): "))
            
            print("C'est moins" if user_value > r_num else "C'est plus")
            print(f"Il reste {max_tries - tries} tentatives")

            tries = tries + 1
        
        if r_num == user_value:
            return "Tu as gagné, {tries} essais"
        else:
            return f"Tu as perdu, le nombre était {r_num}"
        


if __name__ == "__main__":
    tp = TP_Python()
    load_dotenv()

    print("""
▄▖▄▖  ▄▖  ▗ ▌     
▐ ▙▌  ▙▌▌▌▜▘▛▌▛▌▛▌
▐ ▌ ▄▖▌ ▙▌▐▖▌▌▙▌▌▌
        ▄▌        
    """)

    ################################# EXERCIE 1
    exercie = 1
    print("="*10, f"Exercice {exercie}", "="*10)

    print(
        tp.un(
            int(input("Saisissez un nombre entier: "))
        )
    )

    ################################# EXERCIE 2
    exercie = 2
    print("="*10, f"Exercice {exercie}", "="*10)

    nom = str(input("Saisissez votre nom: "))
    prenom = str(input("Saisissez votre prenom: "))
    annee_naissance = int(input("Saisissez votre annee de naissance: "))

    print(
        tp.deux(
            nom, prenom, annee_naissance
        )
    )

    ################################# EXERCIE 3
    exercie = 3
    print("="*10, f"Exercice {exercie}", "="*10)

    print(
        tp.trois(
            int(input("Saisissez un nombre entier positif: "))
        )
    )

    ################################# EXERCIE 4
    exercie = 4
    print("="*10, f"Exercice {exercie}", "="*10)

    print(
        tp.quatre(
            int(input("Saisissez une hauteur: ")),
            int(input("Saisissez une largeur: "))
        )
    )

    ################################# EXERCIE 5
    exercie = 5
    print("="*10, f"Exercice {exercie}", "="*10)

    print(
        tp.cinq()
    )