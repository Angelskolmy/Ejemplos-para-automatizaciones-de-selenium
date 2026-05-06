class EJEMPLO: 

    def __init__(self,ID,name,age ):
         
         self.ID=ID 
         self.name=name 
         self.age=age 

    def imprint (self): 
         
         print(f"--------------------------------") 
         print(f"su identificacion es {self.ID}") 
         print(f"su nombre es {self.name}") 
         print(f"su edad es de {self.age}") 
         print(f"--------------------------------")  

def listar(): 
      
    for i in lista_1:
        i.imprint()


lista_1=[] 

var_for_1= int (input("ingrese la cantidad de estudiantes a registrar "))  

for x in range(0,var_for_1): 
        
    nombre= str(input("ingrrese su nombre: "))  
    identificacion= int(input("ingrese su id: ")) 
    edad= int(input("ingrese su edad ")) 

    objeti_1= EJEMPLO (ID=identificacion, name=nombre, age=edad) 
        

    lista_1.append(objeti_1)

print(lista_1)



    
        