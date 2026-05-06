class relatio: 

    def __init__(self,numeratio,enumeratio): 

        self.numeratio=numeratio 

        self.enumeratio=enumeratio 

    def proceso (self):  

        if self.numeratio > self.enumeratio: 
            print("1")
        elif self.numeratio< self.enumeratio:  
            print("-1") 
        else: 
            print("son iguales")
        
def truque (): 

    varlock= int(input("ingrese el primer valor a comparar: ")) 

    varlock_2= int(input("ingrese el segundo valor a comparar"))

    objeti= relatio (numeratio=varlock,enumeratio=varlock_2) 
    objeti.proceso()

print("relacion A,B") 

Si_no= str(input(f"Desea conocer la relacinn ab? SI o NO: ")).upper() 

while Si_no!="SI"and Si_no!="NO": 
    print("dato invalido") 
    Si_no= str(input(f"Desea conocer la relacinn ab? SI o NO: ")).upper() 

while Si_no == "SI": 

    
    truque ()



    
    Si_no= str(input(f"Desea conocer la relacinn ab? SI o NO: ")).upper() 

    while Si_no!="SI"and Si_no!="NO": 
        print("dato invalido") 
        Si_no= str(input(f"Desea conocer la relacinn ab? SI o NO: ")).upper()     

print("salio del programa")