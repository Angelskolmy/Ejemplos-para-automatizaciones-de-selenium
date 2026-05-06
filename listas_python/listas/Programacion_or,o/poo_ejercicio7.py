class tuqui: 

    def __init__ (self,inptrack):  

        self.inptrack= inptrack

    def zacar (self):  

        r=1
        x=0

        if self.inptrack>10: 
            for trak in range(1,10,1): 
                r+=1
                total_caso_1= r*trak
                print(f"{r}*{trak}={total_caso_1}")
             

        elif self.inptrack<=10: 
            for ruk in range(1, self.inptrack+1):  
                x+=ruk 
            print(f"la suma es de {x}")


        
 



print("calculadora condicional") 

Si_no= str(input(f"desea calcular? SI o NO: ")).upper() 

while Si_no!="SI"and Si_no!="NO": 
    print("dato invalido") 
    Si_no= str(input(f"desea calcular? SI o NO: ")).upper() 

while Si_no == "SI": 

    
    var= int (input("ingrese un numero: "))  

    while var<0: 
        print("dato invalido") 
        var= int (input("ingrese un numero: ")) 

    objeto_l= tuqui(inptrack=var)  
    objeto_l.zacar()






    
    Si_no= str(input(f"desea calcular? SI o NO: ")).upper() 

    while Si_no!="SI"and Si_no!="NO": 
        print("dato invalido") 
        Si_no= str(input(f"desea calcular? SI o NO: ")).upper()     

print("salio del programa")