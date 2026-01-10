
import csv
import os
from itertools import groupby

from Commande import Commande
from Produit import Produit


class StockageCSV:
    """
    Sauvegarde/restaure les commandes via un fichier CSV.
    load() renvoie un générateur (yield) de Commande.
    """

    CHAMPS = ["commande_id", "statut", "produit_id", "produit_nom", "produit_prix", "quantite"]

    def __init__(self, chemin_fichier: str):
        self.__chemin_fichier = chemin_fichier

    @property
    def chemin_fichier(self):
        return self.__chemin_fichier

    def save(self, commandes):
        """
        Écrit TOUTES les commandes dans le CSV (réécriture complète).
        Utilise 'with' pour ne jamais laisser le fichier ouvert.
        """
        with open(self.__chemin_fichier, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=self.CHAMPS)
            writer.writeheader()

            for cmd in commandes:
                # cmd.Products : dict {Produit: quantite}
                for produit, qte in cmd.Products.items():
                    writer.writerow({
                        "commande_id": cmd.ID,
                        "statut": cmd.status,
                        "produit_id": produit.ID,
                        "produit_nom": produit.nom,
                        "produit_prix": produit.Prix,
                        "quantite": qte
                    })

    def load(self):
        """
        Lit le CSV et reconstruit les commandes.
        Renvoie un générateur (yield) -> memory-friendly.
        Utilise itertools.groupby pour regrouper par commande_id.
        """
        if not os.path.exists(self.__chemin_fichier):
            return  # aucun yield

        with open(self.__chemin_fichier, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            # groupby exige que les lignes soient groupées par commande_id (donc tri)
            rows = list(reader)
            rows.sort(key=lambda r: int(r["commande_id"]))

            for commande_id, group_rows in groupby(rows, key=lambda r: int(r["commande_id"])):
                group_rows = list(group_rows)
                # Toutes les lignes du groupe ont le même statut (normalement)
                statut = group_rows[0]["statut"]

                cmd = Commande(commande_id)
                cmd.changer_status(statut)

                for r in group_rows:
                    p = Produit(
                        int(r["produit_id"]),
                        r["produit_nom"],
                        float(r["produit_prix"])
                    )
                    cmd.Ajout_Produit(p, int(r["quantite"]))

                yield cmd
