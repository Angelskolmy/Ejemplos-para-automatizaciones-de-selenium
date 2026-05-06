class trasnporte: 

    def __init__(self,marca,placa): 

        self.placa=placa 
        self.marca=marca 

    def listar_caracteristicas (self): 

        print(f"el autobus es de la marca {self.marca}") 
        print(f"la placa del bus es {self.placa}") 
        print(f"el numero de pasajeros es {self.n_pasajeros}") 

class autobus (trasnporte): 

    def buseta (self,n_pasajeros): 

        self.n_pasajeros=n_pasajeros  


logo= str (input("ingrrese la marca del bus "))     

id= str(input("ingrese el numeor de placa: "))  

pasajeros= int(input("ingrese el numero de pasajeros "))

object= autobus(marca=logo,placa=id,)   

object.buseta(n_pasajeros=pasajeros) 

object.listar_caracteristicas()

        