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
         
             