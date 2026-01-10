from Produit import Produit
from Commande import Commande
from GestionCommandes import GestionCommandes
from StockageCSV import StockageCSV

from Excepetions import (
    NegatifValuesError,
    ProductTypeError,
    ProductExistError,
    CommandeNotFoundError,
    DuplicateCommandeError,
    StatutInvalideError
)

CSV_PATH = "commandes.csv"


def afficher_commande(cmd: Commande):
    print(f"\nCommande {cmd.ID} | Statut: {cmd.status}")
    if not cmd.Products:
        print("  (aucun produit)")
        return

    for produit, qte in cmd.Products.items():
        print(f"  - {produit.ID} | {produit.nom} | {produit.Prix} x {qte}")

    print("  Total =", cmd.calculer_total())


def menu():
    print("\n--- MENU ADMIN ---")
    print("1) Ajouter une commande")
    print("2) Ajouter un produit à une commande")
    print("3) Afficher toutes les commandes")
    print("4) Rechercher une commande")
    print("5) Supprimer une commande")
    print("6) Sauvegarder (CSV)")
    print("7) Charger (CSV)")
    print("0) Quitter")


def main():
    gestion = GestionCommandes()
    stockage = StockageCSV(CSV_PATH)

    while True:
        menu()
        choix = input("Choix: ").strip()

        # 0) quitter
        if choix == "0":
            break

        # 1) ajouter commande
        elif choix == "1":
            try:
                cid = int(input("ID commande: ").strip())
                cmd = Commande(cid)
                gestion.ajouter_commande(cmd)
                print("Commande ajoutée.")
            except ValueError:
                print("Erreur: ID invalide.")
            except (DuplicateCommandeError, ProductTypeError) as e:
                print("Erreur:", e)

        # 2) ajouter produit à commande
        elif choix == "2":
            try:
                cid = int(input("ID commande: ").strip())
                cmd = gestion.rechercher_commande(cid)

                pid = int(input("ID produit: ").strip())
                nom = input("Nom produit: ").strip()
                prix = float(input("Prix produit: ").strip())
                qte = int(input("Quantité: ").strip())

                p = Produit(pid, nom, prix)
                cmd.Ajout_Produit(p, qte)
                print("Produit ajouté à la commande.")
            except ValueError:
                print("Erreur: valeur invalide.")
            except CommandeNotFoundError as e:
                print("Erreur:", e)
            except (NegatifValuesError, ProductTypeError, ProductExistError) as e:
                print("Erreur:", e)

        # 3) afficher toutes les commandes
        elif choix == "3":
            cmds = gestion.commandes
            if not cmds:
                print("Aucune commande.")
            else:
                for c in cmds:
                    afficher_commande(c)

        # 4) rechercher commande
        elif choix == "4":
            try:
                cid = int(input("ID commande: ").strip())
                cmd = gestion.rechercher_commande(cid)
                afficher_commande(cmd)
            except ValueError:
                print("Erreur: ID invalide.")
            except CommandeNotFoundError as e:
                print("Erreur:", e)

        # 5) supprimer commande
        elif choix == "5":
            try:
                cid = int(input("ID commande à supprimer: ").strip())
                gestion.supprimer_commande(cid)
                print("Commande supprimée.")
            except ValueError:
                print("Erreur: ID invalide.")
            except CommandeNotFoundError as e:
                print("Erreur:", e)

        # 6) sauvegarder CSV
        elif choix == "6":
            try:
                stockage.save(gestion.commandes)
                print("Sauvegarde terminée:", CSV_PATH)
            except Exception as e:
                print("Erreur sauvegarde:", e)

        # 7) charger CSV
        elif choix == "7":
            try:
                # on recharge depuis fichier (on repart de zéro)
                gestion = GestionCommandes()

                n = 0
                for cmd in stockage.load():
                    try:
                        gestion.ajouter_commande(cmd)
                        n += 1
                    except DuplicateCommandeError:
                        pass

                print("Chargement terminé. Commandes chargées:", n)
            except Exception as e:
                print("Erreur chargement:", e)

        else:
            print("Choix invalide.")

    print("Fin.")


if __name__ == "__main__":
    main()
