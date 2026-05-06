class nomina: 

    def __init__(self,paga,trabajo_dias,trabajo_horas): 

        self.paga=paga
        self.trabajo_dias=trabajo_dias 
        self.trabajo_horas=trabajo_horas

    def  nomnt (self):   

        pagoPordia= self.paga/self.trabajo_dias 
        pagoPorhora= pagoPordia/self.trabajo_horas  
        horast= self.trabajo_dias*self.trabajo_horas 
        salarioreal= pagoPorhora*horast 

        print(f"su sueldo es de  {salarioreal}")


        
        

        







        




#--------------------------------------------------------------------
print("calculadora de salario") 

tiqui= str(input(f"Desea hacer un calculo SI o NO: ")).upper() 

while tiqui!="SI" and tiqui!="NO": 
    print("dato invalido") 
    tiqui= str(input(f"Desea hacer un calculo SI o NO: ")).upper()

while tiqui == "SI": 

    sueldo= int (input("ingrese su sueldo bruto:  "))  

    while sueldo < 1300000: 
        print("el sueldo minimo es de 1300000") 
        sueldo= int (input("ingrese su sueldo bruto:  ")) 

    Dias_t= int (input("ingrese sus dias trabajados:  "))   

    while Dias_t<1 or Dias_t>30: 
        print("dato invalido el mes tiene 31 dias") 
        Dias_t= int (input("ingrese sus dias trabajados:  ")) 

    horas_d= int (input("ingrese las horas que trabaje por dia")) 

    while horas_d < 0 or horas_d>10: 
        print("la jornada laboral no puede ser de mas de 10")
        horas_d= int (input("ingrese las horas que trabaje por dia"))

    Asta= nomina (paga=sueldo,trabajo_dias=Dias_t,trabajo_horas=horas_d) 
    Asta.nomnt()


    
     





    tiqui= str(input(f"Desea hacer un calculo SI o NO: ")).upper() 

    while tiqui!="SI" and tiqui!="NO": 
        print("dato invalido") 
        tiqui= str(input(f"Desea hacer un calculo SI o NO: ")).upper()

print("salio del programa")