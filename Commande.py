from Produit import Produit

from functools import reduce 
class Commande:
    
    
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
        return self._Products
    @property
    def status(self):
        return self.__status   
    @status.setter
    def status(self,status):
      self.__status=status
     
        
 # Une method pour ajout un produit dans un command
    def Ajout_Produit(self,Produit,Quantite):
        
        if (Quantite<=0):
            print("la quantit dois etre superieur a 0")
        
        else :
            
          if (Produit in self.__Products):
            
            print("le produit deja existe ,augmanter la quantite ")
            self.__Products[Produit]+=Quantite
            
          else:
            
            self.__Products[Produit]=Quantite
 # Une method pour calculer le total
 
    def calculer_total(self):
        
        preier_Total=map(lambda element:element[0].Prix*element[1],self.__Products.items())
        
        Total=reduce(lambda sum,a:sum+a,preier_Total,0)
        
        return Total
      
       
    def __str__(self):
        
       return f"ID :{self.ID}, products:  {self.__Products}, Total : {self.calculer_total()}"
     
    def __repr__(self):
        
      return  f"Command({self.ID},{self.__Products,},{self.calculer_total()})"    
  
  
  
P1 =Produit(1,"remote",30)
P2=Produit(2,"TV",4000)

C=Commande(1)
C.Ajout_Produit(P1,4)
C.Ajout_Produit(P2,5)
TotaleCommand=C.calculer_total()
C.status="Livree"
print(C)
print(C.__repr__())
print(C.status)