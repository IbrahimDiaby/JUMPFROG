import random
import time

class JUMP_FROG:
    planches=[]
    sans_planches=[]
    win_game = []
    dé1 = 0
    dé2 = 0
    mise_de_depart = 0 # En euros
    mise_actuelle = 0 
    nombre_de_traversée = 0
    def __init__(self):
        self.planches=[2,3,4,6,9]
        self.sans_planches=[1,5,7,8]
        self.win_game = [(3,6), (4,5), (6,3)]
        self.dé1 = 1
        self.dé2 = 1
        self.mise_de_depart = 20 
        self.mise_actuelle = 20 
        self.nombre_de_traversée = 0
        print("Initialisation du jeu")
        
        
    def play(self):
        self.mise_actuelle = self.mise_de_depart
        while((self.mise_actuelle > 0) and (self.mise_actuelle <= (2*self.mise_de_depart))):
            self.dé1 = random.randint(1,6)
            self.dé2 = random.randint(1,6)
            sum_dés = self.dé1 + self.dé2

            # Vérification de la partie
            if self.dé1 in [1,5] or (sum_dés in self.sans_planches) or (sum_dés > 9) :
                print("La grenouille est tombé")
                self.mise_actuelle -= sum_dés
            else:
                print("La grenouille a traversé")
                self.nombre_de_traversée += 1
                self.mise_actuelle += sum_dés

        if(self.mise_actuelle <= 0):
            print("Perdu")
        else:
            print(f"Mise actuelle ${self.mise_actuelle}")
        
    def __str__(self):
        result = f"Mise actuelle : {self.mise_actuelle} €"
        return result
        
if __name__=="__main__":
    game = JUMP_FROG()
    game.play()
    
        
    