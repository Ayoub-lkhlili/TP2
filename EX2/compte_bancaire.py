from datetime import datetime


class CompteBancaire:
    _compteur_id = 1  # attribut de classe

    def __init__(self, solde_initial=0.0):
        self.__id = CompteBancaire._compteur_id
        CompteBancaire._compteur_id += 1

        self.__solde = solde_initial
        self._operations = []

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._operations.append(
                (datetime.now(), f"Dépôt +{montant}")
            )

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._operations.append(
                (datetime.now(), f"Retrait -{montant}")
            )

    def get_solde(self):
        return self.__solde

    def get_id(self):
        return self.__id

    def relever(self):
        print(f"Relevé du compte #{self.__id}")
        for date, operation in self._operations:
            print(f"{date.strftime('%Y-%m-%d %H:%M:%S')} - {operation}")
