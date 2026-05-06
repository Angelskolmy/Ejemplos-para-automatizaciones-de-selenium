class ank:  

    def __init__(self,name,ID,not1,not2,not3,not4,promedio): 

        self.name=name 
        self.ID=ID 
        self.not1=not1 
        self.not2=not2 
        self.not3=not3 
        self.not4=not4 
        self.promedio=promedio

    def listar (self): 

        print("-------------------------------------------------")  

        print(f"nombre del estudiante----------{self.name}")
        print(f"ID del estudiante--------------{self.ID}") 
        print(f"nota 1 {self.not1} nota2 {self.not2}") 
        print(f"3 nota {self.not3} 4 nota {self.not4}") 
        print(f"su promedio es -------------{self.promedio}")


        print("-------------------------------------------------")
        

def principal ():   

    calificaciones=[]

    nombre= str(input("ingrese su nombre ")) 

    identificacion= int(input("ingrese su id: ")) 

    while identificacion<1000 or identificacion>10000: 
        print("dato invalido/un id solo puede tene combinaciones de 4 cifras")
        identificacion= int(input("ingrese su id: ")) 

    for x in range(1,4+1):   

        notas_general= float(input(f"ingrese  su {x} nota ")) 

        while notas_general<1 or notas_general>5: 
            print("dato invalido") 
            notas_general= float(input(f"ingrese  su {x} nota "))
        
        calificaciones.append(notas_general)

    promediosssss= sum(calificaciones)/4 

    objetor= ank(name=nombre,ID=identificacion,not1=calificaciones[0],not2=calificaciones[1],not3=calificaciones[2],not4=calificaciones[3],promedio=promediosssss)
    objetor.listar()




Si_no= str(input(f"Desea conocer su promedio? SI o NO: ")).upper() 

while Si_no!="SI"and Si_no!="NO": 
    print("dato invalido") 
    Si_no= str(input(f"Desea conocer su promedio? SI o NO: ")).upper() 

while Si_no == "SI": 

    
   principal()  

   Si_no= str(input(f"Desea conocer su promedio? SI o NO: ")).upper()  
   while Si_no!="SI"and Si_no!="NO": 
    print("dato invalido") 
    Si_no= str(input(f"Desea conocer su promedio? SI o NO: ")).upper()


print("salio del programa")