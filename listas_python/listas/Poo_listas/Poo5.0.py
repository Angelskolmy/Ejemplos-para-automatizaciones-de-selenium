#la idea de progrma es hacer que las funciones sean las qu epasen los inputs a los metodos de la clase con su funcionalidad.

Estudiantes=[] 

class principal:  

    def __init__(self, ID=0,name=0,age=0,nota1=0,nota2=0,nota3=0,nota4=0,promedio=0,finder=0,delter=0): 

        self.ID=ID 
        self.name=name 
        self.age=age 
        self.nota1=nota1 
        self.nota2=nota2 
        self.nota3=nota3 
        self.nota4=nota4 
        self.promedio=promedio 
        self.finder=finder 
        self.delter=delter

    def listar(self): 
        print(f"------------------------{self.name}----------------------")
        print(f"Id del estudiante:--------{self.ID} ") 
        print(f"nombre:-------------------{self.name}") 
        print(f"Edad:---------------------{self.age}") 
        print(f"primera nota {self.nota1} segunda nota {self.nota2} ")   
        print(f"tercera nota{self.nota3} cuarta nota {self.nota4}") 
        print(f"promedio {self.promedio}") 
        print("------------------------------------------------------\n")    

    def consulta (self): 

        for tu in Estudiantes:

            if tu.ID==self.finder:  

                print("dato encontrado")  

                tu.listar()  

                break

            else: 
                print("no encontrado")  
                

    def eliminacion (self): 

        for ral in Estudiantes: 

            if ral.ID==self.delter: 

             print("dato encontradp")   
             Estudiantes.remove(ral)
             print("estudiante eliminado") 
             break 

            else: 
                print("dato no encontrado") 

    



                


    


def ingresar_datos ():   

    valerford= int(input("ingrese cuantos estudiantes se registraran: "))  

    while valerford<1: 
        print("dato invalida") 
        valerford= int(input("ingrese cuantos estudiantes se registraran: "))

    for val in range (1,valerford+1,1):  

        notas=[]

        print(f"------------------------Estudiante--{val}---------------------------------------")

        nombre_estudiante= str (input("ingrese el nombre del estudiante: ")) 

        ID_estudiante= int(input("ingrese su id: ")) 

        while ID_estudiante<1000 or ID_estudiante>10000: 
            print("dato invalido/un id solo puede tener combinaciones de 4 numeros") 
            ID_estudiante= int(input("ingrese su id: ")) 

        edad_estudiante= int(input("ingrese su edad: ")) 

        while edad_estudiante<5: 
            print("dato invalido/solo niños mayores de 4 años estudian ")  
            edad_estudiante= int(input("ingrese su edad: "))  

        for notes in range(1,4+1): 

            value= float (input(f"ingrese la {notes}:  ")) 

            while value<1 or value>5: 
                print("dato invalido/las notas van de 1 a 5") 
                value= float (input(f"ingrese la {notes}:  ")) 

            notas.append(value) 

        op_prom= sum(notas)/len(notas)   

        #---------------------------------------------------------------------------------------- 

        Alumno= principal (name=nombre_estudiante,ID=ID_estudiante,age=edad_estudiante,nota1=notas[0],nota2=notas[1],nota3=notas[2],nota4=notas[3],promedio=op_prom)
        Alumno.listar() 
        Estudiantes.append(Alumno) 

        #----------------------------------------------------------------------------------------

def busquedas_est (): 

    buscar= int (input("ingrese el id del estudiante a buscar: "))  
    while buscar<1000 or buscar>10000: 
        print("dato invalido/un id solo puede tener combinaciones de 4 numeros") 
        buscar= int (input("ingrese el id del estudiante a buscar: "))  

    Alumno_busqueda= principal(finder=buscar) 
    Alumno_busqueda.consulta()

def eliminacion_est():  

    deletear= int (input("ingrese el id del estudiante a eliminar: "))  
    while deletear<1000 or deletear>10000: 
        print("dato invalido/un id solo puede tener combinaciones de 4 numeros") 
        deletear= int (input("ingrese el id del estudiante a eliminar: "))    

    Alumno_borrar= principal (delter=deletear) 
    Alumno_borrar.eliminacion ()

def todo_imprimir (): 

    tamaño= len(Estudiantes) 

    if tamaño>0: 
        for rikard in Estudiantes: 

            rikard.listar() 

    else: 
        print("no se pede imprimir lista vacia")






    

    


print(''' 
    1.INGRESAR 
    2.BUSCAR 
    3.ELIMINAR 
    4.LISTAR
''') 

ingresar= int(input("ingrese la opcion deseada: ")) 

while ingresar<0 or ingresar>4: 

    print("dato invalido")  
    ingresar= int(input("ingrese la opcion deseada: ")) 

while ingresar>=1 and ingresar<=4: 

    if ingresar ==1: 
       ingresar_datos ()

    elif ingresar== 2: 
        busquedas_est ()

    elif ingresar== 3: 
       eliminacion_est()

    elif ingresar== 4: 
        todo_imprimir ()

   




    print(''' 
    1.INGRESAR 
    2.BUSCAR 
    3.ELIMINAR 
    4.LISTAR
    ''') 

    ingresar= int(input("ingrese la opcion deseada: ")) 

    while ingresar<0 or ingresar>4: 

        print("dato invalido")  
        ingresar= int(input("ingrese la opcion deseada: "))  

print("salio del programa")


