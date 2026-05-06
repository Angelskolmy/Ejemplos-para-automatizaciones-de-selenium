class pitagoraz:  

    def __init__(self,cat1,cat2): 

        self.cat1=cat1  
        self.cat2=cat2 
 
    def hipotenuza (self):  

        Cacu1= self.cat1**2 
        Cacu2= self.cat2**2 
        resultado= (Cacu1+Cacu2)**0.5  
        print(f"el reultado de la hipotenuza es {resultado}") 





        
        





#-------------------------------------------------------------------------------------
print("Teorema de pitagoras")  


Acceso=str(input(f"Desea hacer un calculo SI o NO: ")).upper() 

while Acceso!="SI" and Acceso!="NO":
    print("dato invalido") 
    Acceso=str(input(f"Desea hacer un calculo SI o NO: ")).upper()  

while Acceso=="SI":   

    Driver_1= int(input("ingrese el cateto numero1:  ")) 

    Driver_2= int(input("ingrese el cateto numero2:  ")) 

    Hipno= pitagoraz (cat1=Driver_1,cat2=Driver_2) 

    Hipno.hipotenuza()

    Acceso=str(input(f"Desea hacer un calculo SI o NO: ")).upper() 

    while Acceso!="SI" and Acceso!="NO":
        print("dato invalido") 
        Acceso=str(input(f"Desea hacer un calculo SI o NO: ")).upper() 


print("salio del programa")

