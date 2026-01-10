from Commande import Commande
from Excepetions import (
    ProductTypeError,
    CommandeNotFoundError,
    DuplicateCommandeError,
    StatutInvalideError
)
from functools import reduce


class GestionCommandes:
    """
    Gère l'ensemble des commandes
     ->dict {id_commande: Commande} pour recherche rapide
    """

    STATUTS_VALIDES = {"En cours", "Livree"}
    """
    status de reference (bach nsta3mlo if in ir not )
    """

    def __init__(self):
        self.__commandes = {}

    @property
    def commandes(self):
        # On renvoie une vue "liste" (pratique pour save)
        return list(self.__commandes.values())

    def ajouter_commande(self, commande: Commande):
        if not isinstance(commande, Commande):
            raise ProductTypeError("ajouter_commande attend un objet de type Commande")

        if commande.ID in self.__commandes:
            raise DuplicateCommandeError(f"Commande d'ID {commande.ID} déjà existante")

        self.__commandes[commande.ID] = commande

    def rechercher_commande(self, id_commande: int) -> Commande:
        try:
            return self.__commandes[id_commande]
        except KeyError:
            raise CommandeNotFoundError(f"Commande {id_commande} introuvable")

    def supprimer_commande(self, id_commande: int):
        if id_commande not in self.__commandes:
            raise CommandeNotFoundError(f"Impossible de supprimer : commande {id_commande} introuvable")
        del self.__commandes[id_commande]

    def filtrer_par_statut(self, statut: str):
        """
        Retourne un générateur (yield) 
        """
        if statut not in self.STATUTS_VALIDES:
            raise StatutInvalideError(f"Statut invalide: {statut}")

        for cmd in self.__commandes.values():
            if cmd.status == statut:
                yield cmd

    def total_ventes(self, seulement_livrees=True) -> float:
        """
        Utilise map + reduce (programmation fonctionnelle)
        """
        cmds = self.__commandes.values()

        if seulement_livrees:
            cmds = filter(lambda c: c.status == "Livree", cmds)

        totaux = map(lambda c: c.calculer_total(), cmds)
        return reduce(lambda a, b: a + b, totaux, 0.0)

    def __str__(self):
        return f"GestionCommandes(nb_commandes={len(self.__commandes)})"

    def __repr__(self):
        return f"GestionCommandes({list(self.__commandes.keys())})"
