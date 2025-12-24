class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0):
        self._titulaire = titulaire
        self.__solde = solde_initial
        self._operations = []

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._operations.append(f"Dépôt : +{montant}")
        else:
            print("Montant invalide.")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._operations.append(f"Retrait : -{montant}")
        else:
            print("Fonds insuffisants ou montant invalide.")

    @property
    def solde(self):
        return self.__solde

    def afficher_operations(self):
        print("Historique des opérations :")
        for op in self._operations:
            print("-", op)

    def __str__(self):
        return f"Titulaire : {self._titulaire}, Solde : {self.solde} €"

class CompteEpargne(CompteBancaire):
    def __init__(self, titulaire, solde_initial=0, taux_interet=0.02):
        super().__init__(titulaire, solde_initial)
        self._taux_interet = taux_interet

    def calculer_interet(self):
        interet = self.solde * self._taux_interet
        self.deposer(interet)
        return interet
if __name__ == "__main__":
    compte = CompteEpargne("Ali", 1000, 0.03)
    compte.deposer(200)
    compte.retirer(150)

    interet = compte.calculer_interet()
    print(f"Intérêt ajouté : {interet} €")

    print(compte)
    compte.afficher_operations()

    # Modification interdite
    compte.solde = 500  # AttributeError
