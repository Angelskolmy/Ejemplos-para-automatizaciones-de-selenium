class tracer: 

    def __init__(self,numero_limite): 
        self.numero_limite=numero_limite 

    def operation (self):  
        
        local=[]

        for x in range (2,self.numero_limite+1,2):  
            local.append(x) 
        varlas= sum(local) 
        print(f"numeros a sumar {local} resultado {varlas}")


        




print("suma pares") 

Si_no= str(input(f"Desea hacer un calculo de tiempo? SI o NO: ")).upper() 

while Si_no!="SI"and Si_no!="NO": 
    print("dato invalido") 
    Si_no= str(input(f"Desea hacer un calculo de tiempo? SI o NO: ")).upper() 

while Si_no == "SI": 

    lacer= int(input("ingrese el numero hasta el que se va a sumar: "))
   

    objeto= tracer (numero_limite=lacer)

    objeto.operation()




    
    Si_no= str(input(f"Desea hacer un calculo de tiempo? SI o NO: ")).upper() 

    while Si_no!="SI"and Si_no!="NO": 
        print("dato invalido") 
        Si_no= str(input(f"Desea hacer un calculo de tiempo? SI o NO: ")).upper()    

print("salio del programa")