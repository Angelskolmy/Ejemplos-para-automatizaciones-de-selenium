Diccionario_principal={} 
id_estd=0

def consultar ():  


    N_estudiantes= int (input("cuantos estudiantes consultaran: "))  

    while N_estudiantes<1: 
        print("datos invalidos") 
        N_estudiantes= int (input("cuantos estudiantes consultaran: "))  


    for x in range (1,N_estudiantes+1,1): 

        notas=[]

        print(f"-------------------Ingresar datos estudiante {x}----------------------") 
        Nombre= str(input("ingrese su nombre: "))
        id_estd= int(input("ingrese su id sin puntos ni comas: "))  
        
        for value in range(0,4,1):   
            nota_est= float (input(f"ingrese la {value} nota: "))  

            while nota_est<0 or nota_est>5: 
                print("dato invalido") 
                nota_est= float (input(f"ingrese la {value} nota: "))

            notas.append(nota_est)   
            
        print("--------------------------------------------------------------------") 

        prom_1=sum(notas)
        prom_2= len(notas) 
        Resultado_prom=  prom_1/prom_2 

        if Resultado_prom<3.5: 

            Estado=("desaprobado")

        elif Resultado_prom>=3.5: 
            Estado= ("aprobado")


        Diccionario_principal[id_estd]= {

            "Nombre:": Nombre,
            "id:" : id_estd, 
            "Notas:": notas, 
            "promedio": Resultado_prom, 
            "Estado": Estado  }    
      
   
def Buscar (): 

    Dato_Busqueda= int(input("ID dl estudiante a buscar//:  "))      


    if Dato_Busqueda in Diccionario_principal: 

        print("estudiante encontrado") 
        print(f"nombre{Diccionario_principal[Dato_Busqueda]}")  
        
    else: 
        print(f"estudiante indentificaco con el id: {Dato_Busqueda} no esta en el sistema") 
        
    
def Eliminar (): 

    Dato_eliminar= int (input("ingrese el id del estudiante a eliminar ")) 

    if Dato_eliminar in Diccionario_principal: 
        print("estudiante encontrado") 
        Diccionario_principal.pop(Dato_eliminar)
        print(f"estudiante identificado con el id {Dato_eliminar} eliminado")  

    else: 
        print(f"dato no encontrado") 


def listar (): 

    var_l= len(Diccionario_principal) 

    if var_l>0: 
        print(f"Esta es la lista actual de estudiantes{Diccionario_principal}") 

    else:
        print("no se puede imprimir, base de datos vacia")

     
    

    



