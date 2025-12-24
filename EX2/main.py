from client import Client
from compte_bancaire import CompteBancaire


def main():
    client = Client("Yassir")

    compte1 = CompteBancaire(200)
    compte2 = CompteBancaire(500)

    client.ajouter_compte(compte1)
    client.ajouter_compte(compte2)

    compte1.deposer(100)
    compte1.retirer(50)

    compte2.retirer(200)

    client.afficher()
    print()
    compte1.relever()


if __name__ == "__main__":
    main()
