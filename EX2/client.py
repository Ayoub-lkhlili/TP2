from compte_bancaire import CompteBancaire


class Client:
    def __init__(self, nom):
        self.nom = nom
        self.comptes = []

    def ajouter_compte(self, compte: CompteBancaire):
        self.comptes.append(compte)

    def afficher(self):
        print(f"Client : {self.nom}")
        for compte in self.comptes:
            print(
                f"  Compte #{compte.get_id()} → Solde : {compte.get_solde()}€"
            )
