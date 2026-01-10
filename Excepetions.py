class ProductTypeError(Exception) :
    
    """Une exception lancer si l'objet de type defferent a Produit"""
    
    def __init__(self,Message):
        super().__init__(Message)
        
class NegatifValuesError(Exception) :
    
    """ cette exception lancer si une value nagetif doit etre positif """
    def __init__(self,Message):
        super().__init__(Message)
     
    

    
    
class ProductExistError(Exception):
    
    """Une exceotion si un Produit est deje existe"""
    def __init__(self,Message):
         super().__init__(Message)    
         
class CommandeNotFoundError(Exception):
    """Levée quand une commande n'existe pas."""
    def __init__(self, message="Commande introuvable"):
        super().__init__(message)

class DuplicateCommandeError(Exception):
    """Levée quand on tente d'ajouter une commande avec un ID déjà présent."""
    def __init__(self, message="Commande déjà existante"):
        super().__init__(message)

class StatutInvalideError(Exception):
    """Levée quand un statut est invalide."""
    def __init__(self, message="Statut invalide"):
        super().__init__(message)
