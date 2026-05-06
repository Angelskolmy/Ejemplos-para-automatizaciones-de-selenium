class nominee: 

    def __init__(self,name,dayt,page): 

        self.name=name  
        self.dayt=dayt 
        self.page=page  

    def documentacion (self): 

        sueldo_diario= self.page/30 
        sueldo_real= sueldo_diario*self.dayt

        print("-------------------------------------------------------------")  

        print(f"nombre---------------{self.name}----") 
        print(f"sueldo bruto---------{self.page}----") 
        print(f"dias trabajados------{self.dayt}----") 
        print(f"dueldo por dia-------{sueldo_diario}") 
        print(f"sueldo real----------{sueldo_real}")

        print("-------------------------------------------------------------") 

        
        



print("nomina") 

Si_no= str(input(f"Desea hacer un calculo de nomina? SI o NO: ")).upper() 

while Si_no!="SI"and Si_no!="NO": 
    print("dato invalido") 
    Si_no= str(input(f"Desea hacer un calculo de nomina? SI o NO: ")).upper() 

while Si_no == "SI": 

    var_for= int(input("ingrese la cantidad de obreros a incluir en nomina: ")) 

    while var_for<1: 
        print("dato invalido")
        var_for= int(input("ingrese la cantidad de obreros a incluir en nomina: ")) 

    for nomina in range(0,var_for,1):

        nombre=str(input("ingrese el nombre del empleado ")) 

        Numero_diasT=int(input("cuantos dias trabajo este mes ")) 
        while Numero_diasT>30:
            print(f"dato ingresado {Numero_diasT} invalido el mes comercial tiene 30 dias/ingrese el numero nuevamente")
            Numero_diasT=int(input("cuantos dias trabajo este mes "))
        
        Sueldo=int(input("ingrese su salario "))
        while Sueldo<1300000:
            print(f"su salario {Sueldo} es menor al salrio minimo vigente de 1300000/ingrse su sueldo nuevamente") 
            Sueldo=int(input("ingrese su salario ")) 

        objeto_keter= nominee(name=nombre,dayt=Numero_diasT,page=Sueldo) 
        objeto_keter.documentacion()




    
    Si_no= str(input(f"Desea hacer un calculo de nomina? SI o NO: ")).upper() 

    while Si_no!="SI"and Si_no!="NO": 
        print("dato invalido") 
        Si_no= str(input(f"Desea hacer un calculo de nomina? SI o NO: ")).upper()   

print("salio del programa")