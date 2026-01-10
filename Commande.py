from Excepetions import(ProductExistError,NegatifValuesError,ProductTypeError)
from functools import reduce 
from Produit import Produit

class Commande:
    """
    Products is a dict --->{Produit :qte}
    """
    
    def __init__(self,ID):
          
        self.__ID=ID
        self.__Products={}
        self.__status="En cours"
        
        
# Define les getters et les setters


    @property
    def ID(self):
        return self.__ID
    
    @property
    def Products(self):
        return self.__Products
    @property
    def status(self):
        return self.__status   
    
    def changer_status(self,status):
        
        if status == "En cours":
         self.__status = status
        elif status == "Livree":
          self.__status = status
 
 # Une method pour ajout un produit dans un command
    def Ajout_Produit(self,produit,Quantite):
        if not isinstance(produit,Produit) :
            
             # lancer une exception  si le type est deffirent de Produit 
            
            raise ProductTypeError("c'est non de type Produit")
                
        if (Quantite<=0):
            
            # lancer une exception  si la qauntite est negatif 
            
            raise NegatifValuesError(f"quantite doit etre positif dans la produit : {produit} ")
            
        if (produit in self.__Products):
            
             # lancer une exception  si le Produit est deja exist 
            
           raise ProductExistError(F"Le produit {produit.nom} deja exist dans la Command d'ID: {self.__ID}")
            
            
        else:
            
            self.__Products[produit]=Quantite
            
 # Une method pour calculer le total 
 
    def calculer_total(self):
        
        premier_Total=map(lambda element:element[0].Prix*element[1],self.Products.items())
        
        Total=reduce(lambda sum,a:sum+a,premier_Total,0)
        
        return Total
       
    def __str__(self):
        
       return f"ID :{self.ID}, produits:  {self.__Products}, Total : {self.calculer_total()} DH"
     
    def __repr__(self):
        
      return  f"Commande ({self.ID},{self.__Products},{self.calculer_total()})"    