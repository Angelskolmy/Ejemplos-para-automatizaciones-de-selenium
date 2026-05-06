class calculadora: 

    def __init__(self,valor1,valor2): 

        self.valor1=valor1 
        self.valor2=valor2 

    def suma (self): 

        var= self.valor1+self.valor2 
        print(f"la suma es de {self.valor1}+{self.valor2}={var}") 

    def resta (self):  

        var1= self.valor1-self.valor2 
        print(f"la resta es de {self.valor1}-{self.valor2}={var1}")  

    def multiplicacion (self): 

        var2= self.valor1*self.valor2 
        print(f"la multiplicacion es de {self.valor1}*{self.valor2}={var2}")  

    def division (self): 

        var3= self.valor1/self.valor2 
        print(f"la multiplicacion es de {self.valor1}/{self.valor2}={var3}")




         



print(''' 

    1.sumar
    2.restar
    3.multiplicar
    4.diivision 
    0.cerrar
''')  

var_opcion= int(input("ingrese la opcion: ")) 

while var_opcion<0 or var_opcion>4: 
    print("dato invalido")
    var_opcion= int(input("ingrese la opcion: "))

while var_opcion>=1 and var_opcion<=4: 

    if var_opcion==1: 
        
        numero1= int(input("primer numero// ")) 

        while numero1<0: 
            print("dato invalido") 
            numero1= int(input("primer numero// ")) 

        numero2= int(input("sgundo numero// ")) 

        while numero2<0:
            print("dato invalido")  
            numero2= int(input("sgundo numero// ")) 

        objeto_calc= calculadora(valor1=numero1,valor2=numero2) 
        objeto_calc.suma()


    elif var_opcion==2: 

        numero1= int(input("primer numero// ")) 

        while numero1<0: 
            print("dato invalido") 
            numero1= int(input("primer numero// ")) 

        numero2= int(input("sgundo numero// ")) 

        while numero2<0:
            print("dato invalido")  
            numero2= int(input("sgundo numero// ")) 

        objeto_calc= calculadora(valor1=numero1,valor2=numero2) 
        objeto_calc.resta()

    elif var_opcion==3: 

        numero1= int(input("primer numero// ")) 

        while numero1<0: 
            print("dato invalido") 
            numero1= int(input("primer numero// ")) 

        numero2= int(input("sgundo numero// ")) 

        while numero2<0:
            print("dato invalido")  
            numero2= int(input("sgundo numero// ")) 
        
        objeto_calc= calculadora(valor1=numero1,valor2=numero2) 
        objeto_calc.multiplicacion()
        

    elif var_opcion==4:  

        numero1= int(input("primer numero// ")) 

        while numero1<0: 
            print("dato invalido") 
            numero1= int(input("primer numero// ")) 

        numero2= int(input("sgundo numero// ")) 

        while numero2<0:
            print("dato invalido")  
            numero2= int(input("sgundo numero// ")) 

        objeto_calc= calculadora(valor1=numero1,valor2=numero2) 
        objeto_calc.division()


    print(''' 

    1.sumar
    2.restar
    3.multiplicar
    4.diivision 
    0.cerrar
    ''')      
        
    var_opcion= int(input("ingrese la opcion: ")) 

    while var_opcion<0 or var_opcion>4:     
        print("dato invalido")
        var_opcion= int(input("ingrese la opcion: ")) 

print("salio del programa")


