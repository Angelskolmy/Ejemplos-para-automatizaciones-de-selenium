class Descuelto: 

    def __init__(self,comp_initial):  

        self.comp_initial=comp_initial 

    def descuento(self): 

        porcentaje_desc= self.comp_initial*0.25
        
        reultado= self.comp_initial+porcentaje_desc 

        print(f"su salario es de {self.comp_initial} y con el 25% de aumento en su sueldo su sueldo nuevo es de {reultado}")





#----------------------------------------------------------------
print("aumento de salario del 25%") 

Si_no= str(input(f"Desea saber el incremento de su salario SI o NO: ")).upper() 

while Si_no!="SI"and Si_no!="NO": 
    print("dato invalido") 
    Si_no= str(input(f"Desea saber el incremento de su salario SI o NO: ")).upper() 

while Si_no == "SI": 

    Finral= int (input("ingrese su salario: ")) 

    magna= Descuelto (comp_initial=Finral) 
    magna.descuento()
     





    
    Si_no= str(input(f"Desea saber el incremento de su salario SI o NO: ")).upper() 

    while Si_no!="SI"and Si_no!="NO": 
        print("dato invalido") 
        Si_no= str(input(f"Desea saber el incremento de su salario SI o NO: ")).upper()  

print("salio del programa")