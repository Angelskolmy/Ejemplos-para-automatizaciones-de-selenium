class conversion: 

    def __init__ (self, Kilometro=0, metro=0, Kilogramo=0):  

        self.Kilometro = Kilometro   
        self.metro = metro 
        self.Kilogramo = Kilogramo 

    def primerOP_conversion (self): 

        ConversionOP_1= self.Kilometro * 1000 
        print(f"La distancia ingresada de {self.Kilometro} km pasada a metros son {ConversionOP_1} M ")  
    
    def SegundaOp_conversion (self): 

        Conversion_2= self.metro * 100 
        print(f"la distacia ingresada de {self.metro} M pasada a centimetros son {Conversion_2} Cm") 

    def Terceraop_onversion (self):

        Conversion_3= self.Kilogramo*1000  
        print(f"la distacia ingresada de {self.Kilogramo} Kg pasada a gramos son {Conversion_3} g")


#---------------------------------------------------------------------------------------------]
print("menu conversiones") 

print(''' 
    1. Kilometro a metro 
    2. Metro a centimetro 
    3. Kilogramo a gramo  
    0. salir
''')  

opcion= int (input("ingrese el numero de opcion deseado//:  ")) 

while opcion<0 or opcion>3: 
    print("opcion inexistente") 
    opcion= int (input("ingrese el numero de opcion deseado//:  "))

while opcion>=1 and opcion<=3:  

    if opcion == 1: 
        Dato_distacia = float(input("ingresa la distacia: ")) 
        Objeto_1= conversion(Kilometro=Dato_distacia) 
        Objeto_1.primerOP_conversion()
        
        

    elif opcion == 2: 
        Dato_distacia = float(input("ingresa la distacia: ")) 
        objeto_2= conversion(metro=Dato_distacia) 
        objeto_2.SegundaOp_conversion()

    elif opcion == 3: 
        Dato_distacia = float(input("ingresa la distacia: "))  
        objet_3= conversion(Kilogramo=Dato_distacia) 
        objet_3.Terceraop_onversion()
        

    print(''' 
    1. Kilometro a metro 
    2. Metro a centimetro 
    3. Kilogramo a gramo  
    0. salir
    ''')  

    opcion= int (input("ingrese el numero de opcion deseado//:  ")) 

    while opcion<0 or opcion>3: 
        print("opcion inexistente") 
        opcion= int (input("ingrese el numero de opcion deseado//:  "))

print("salio del programa") 

#---------------------------------------------------------------------------------------------]




