from Excepetions import (NegatifValuesError,ProductTypeError)

class Produit :
    
    def __init__(self,ID,nom,Prix):
        
        if not isinstance(ID,int)  :
            
            raise ProductTypeError( f"Invalide Type d'ID de l'objet  ")
        
        if not isinstance(nom,str)  :
            
           raise ProductTypeError( "Invalide Type dans le nom  ")
     
        if not isinstance(Prix,(int,float))  :
            
            raise NegatifValuesError("le prix doit etre un nombre ")
        
        if(Prix<0):
            
            raise NegatifValuesError("le prix doit etre superieur a 0")
        
        self.__nom=nom  
        self.__Prix=Prix
        self.__ID=ID

 # Define les getters et les setters      
   
    @property
    def nom(self):
        return self.__nom
    @property
    def ID(self):
        return self.__ID
    @property
    def Prix(self):
        return self.__Prix
    
    @nom.setter
    def nom(self,nom):
        self.__nom=nom
        
    @ID.setter
    def ID(self,ID):
        self.__ID=ID
    @Prix.setter
    def Prix(self,Prix):
        if(Prix>0):
         self.__Prix=Prix
        else :
         raise NegatifValuesError("le prix doit etre superieur a 0")
     
    def __str__(self):
        
        return f" ID: {self.ID} Name : {self.nom} , Prix: {self.Prix}DH \n"
    
    def __repr__(self):
        
        return f"Produit({self.ID},{self.nom},{self.Prix})"
    

        
   
    
        
        
        