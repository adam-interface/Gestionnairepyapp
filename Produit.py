class Produit :
    def __init__(self,ID,Name,Prix):
      
        self.__Name=Name  
        self.__Prix=Prix
        self.__ID=ID
        
 # Define les getters et les setters        
    @property
    def Name(self):
        return self.__Name
    @property
    def ID(self):
        return self.__ID
    @property
    def Prix(self):
        return self.__Prix
    
    @Name.setter
    def Name(self,Name):
        self.__Name=Name
        
    @ID.setter
    def ID(self,ID):
        self.__ID=ID
    @Prix.setter
    def Prix(self,Prix):
        if(Prix>0):
         self.__Prix=Prix
        else :
         print("le prix doit etre superieur a 0")
        
    def __str__(self):
        
        return f" Name : {self.Name} , Prix: {self.Prix}DH \n"
    
    def __repr__(self):
        
        return f"Produit({self.ID},{self.Name},{self.Prix})"
    
         
        
    

        
   
    
        
        
        