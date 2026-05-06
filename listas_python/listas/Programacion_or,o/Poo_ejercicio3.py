class Descuelto: 

    def __init__(self,comp_initial):  

        self.comp_initial=comp_initial 

    def descuento(self): 

        porcentaje_desc= self.comp_initial*0.15
        
        reultado= self.comp_initial-porcentaje_desc 

        print(f"el total de su compra es de {self.comp_initial} y con el 15% de descuento su total es de {reultado}")





#----------------------------------------------------------------
print("descuento de tienda") 

Si_no= str(input(f"Desea hacer un calculo SI o NO: ")).upper() 

while Si_no!="SI"and Si_no!="NO": 
    print("dato invalido") 
    Si_no= str(input(f"Desea hacer un calculo SI o NO: ")).upper()  

while Si_no == "SI": 

    Finral= int (input("ingrese el valor de su compra: ")) 

    magna= Descuelto (comp_initial=Finral) 
    magna.descuento()
     





    Si_no= str(input(f"Desea hacer un calculo SI o NO: ")).upper() 

    while Si_no!="SI"and Si_no!="NO": 
        print("dato invalido") 
        Si_no= str(input(f"Desea hacer un calculo SI o NO: ")).upper() 

print("salio del programa")