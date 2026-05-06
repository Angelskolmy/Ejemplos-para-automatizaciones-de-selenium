class segss: 

    def __init__(self,hors,mins,segs): 

        self.hors=hors
        self.mins=mins 
        self.segs=segs 

    def conversor (self): 

        horas_seg= self.hors*3600 
        mins_seg= self.mins*60
        total_segs= horas_seg+mins_seg+self.segs 
        print(f"ingreso {self.hors} horas, {self.mins} mintos, y {self.segs} segundos")    
        print(f"su total de segudos es {total_segs}")



print("segundos universales") 

Si_no= str(input(f"Desea hacer un conversion de tiempo? SI o NO: ")).upper() 

while Si_no!="SI"and Si_no!="NO": 
    print("dato invalido") 
    Si_no= str(input(f"Desea hacer un conversion de tiempo? SI o NO: ")).upper()  

while Si_no == "SI": 

    horas=int(input("ingresa las horas a convertir: ")) 
    minutos= int(input("ingrese la cantidad de minutos a convertir: ")) 
    segundos= int(input("ingrese la cantidad de segundos: "))

     
    objeto_1= segss (hors=horas,mins=minutos,segs=segundos) 
    objeto_1.conversor()




    
    Si_no= str(input(f"Desea hacer un conversion de tiempo? SI o NO: ")).upper()  

    while Si_no!="SI"and Si_no!="NO": 
        print("dato invalido") 
        Si_no= str(input(f"Desea hacer un conversion de tiempo? SI o NO: ")).upper()   

print("salio del programa")