class geometria: 

    def __init__(self, base=0,heigth=0,radius=0): 

        self.base=base 
        self.height=heigth 
        self.radius=radius 

    def triangulo (self): 

        area_triangulo= (self.base*self.height)/2

        print(f" base del triangulo {self.base} cm, altura dle triangulo {self.height} su area es de {area_triangulo}cm") 

    def rectangulo (self):

        area_rectangulo= self.base*self.height
        print(f"base del rectangulo {self.base} cm, altura del rectangulo {self.height}, su area es {area_rectangulo}cm") 

    def circulo (self): 

        radio_potencia= self.radius**2 

        area_circulo= radio_potencia*3.1416 

        print(f"el radio del circulo es de {self.radius}, su area es de {area_circulo}")

        
def treslados (): 

    altura_t= int(input("ingrese la altura del triangulo "))  

    while altura_t<1: 
        print("dato invalido") 
        altura_t= int(input("ingrese la altura del triangulo "))  

    base_t= int(input("ingrese la base del triangulo" ))  

    while base_t<1: 
        print("dato invalido")  
        base_t= int(input("ingrese la base del triangulo" ))  

    triage= geometria (base=base_t, heigth=altura_t) 
    triage.triangulo() 



def cuadrado_largo ():  

    altura_Rec= int(input("ingrese la altura del rectangulo "))  

    while altura_Rec<1: 
        print("dato invalido") 
        altura_Rec= int(input("ingrese la altura del rectangulo "))    

    base_Rec= int(input("ingrese la base del rectangulo  " ))  

    while base_Rec<1: 
        print("dato invalido")  
        base_Rec= int(input("ingrese la base del rectangulo " ))

    rectan= geometria (base=base_Rec, heigth=altura_Rec)  
    rectan.rectangulo()


def redondo (): 

    radiante= int(input("ingrese el radio del circulo ")) 

    while radiante <1:  
        print("dato invalido") 
        radiante= int(input("ingrese el radio del circulo "))   

    uroboros= geometria(radius=radiante)
    uroboros.circulo()








         









print(''' 

    1.triangulo
    2.rectangulo
    3.circulo
    0.cerrar
''')  

var_opcion= int(input("ingrese la opcion: ")) 

while var_opcion<0 or var_opcion>3: 
    print("dato invalido")
    var_opcion= int(input("ingrese la opcion: "))

while var_opcion>=1 and var_opcion<=3: 

    if var_opcion==1: 
        
        treslados ()

    elif var_opcion==2: 

        cuadrado_largo ()

    elif var_opcion==3: 

        redondo ()



    print(''' 

    1.triangulo
    2.rectangulo
    3.circulo
    0.cerrar
    ''')    
        
    var_opcion= int(input("ingrese la opcion: ")) 

    while var_opcion<0 or var_opcion>3:     
        print("dato invalido")
        var_opcion= int(input("ingrese la opcion: ")) 

print("salio del programa")
