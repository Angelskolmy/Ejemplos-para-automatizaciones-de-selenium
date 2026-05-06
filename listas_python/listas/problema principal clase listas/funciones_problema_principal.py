Dias=[] 
Temperaturas=[]  

def ingresar():  

    dias_ingresados=int(input("cuantos dias va a registrar:  ")) 
    while dias_ingresados>7 or dias_ingresados<1: 
        print("dato invalido, la semana solo tiene 7 dias") 
        dias_ingresados=int(input("cuantos dias va a registrar: "))   

    for ingresar in range (0,dias_ingresados,1): 

        dias_list=str(input("nombre del dia:  "))
        Dias.append(dias_list) 


    for ingresar in range (0,dias_ingresados,1):

        Promedio_list=int(input("temperatura promedio del dia:  "))  
        Temperaturas.append(Promedio_list)
     

def Buscar(): 
    
    busqueda= str(input("ingrese el dia de la semana a buscar ")) 

    for bsq in range(0,len(Dias)): 

        if busqueda in Dias: 
            print(f"dia {busqueda} encontrado el la lista")  
            
            if busqueda == Dias[0]: 
                print(f"temperatura promedio del dia: {Temperaturas[0]}") 
                break
                

            elif busqueda == Dias[1]: 
                print(f"temperatura promedio del dia: {Temperaturas[1]}") 
                break
               
            
            elif busqueda == Dias[2]:
                print(f"temperatura promedio del dia: {Temperaturas[2]}") 
                break
                

            elif busqueda == Dias[3]: 
                print(f"temperatura promedio del dia: {Temperaturas[3]}") 
                break
                

            elif busqueda == Dias[4]: 
                print(f"temperatura promedio del dia: {Temperaturas[4]}")  
                break
                
            
            elif busqueda == Dias[5]: 
                print(f"temperatura promedio del dia: {Temperaturas[5]}") 
                break
                 

            elif busqueda == Dias[6]: 
                print(f"temperatura promedio del dia: {Temperaturas[6]}") 
                break
        else: 
            print("dia no encontrado") 
            break
    

def Eliminar(): 

    Eliminar= str (input("ingrese dia a Eliminar//: "))     

    for elr in range (0,len(Dias)):   
         
        if Eliminar in Dias: 

            print(f"dia {Eliminar} encontrado, procediendo a eliminar:  ")
            
            if Eliminar == Dias[0]: 
                
                Dias.pop(0) 
                Temperaturas.pop(0) 
                print(Dias,Temperaturas) 
                break
       
            elif Eliminar == Dias[1]: 
            
                Dias.pop(1) 
                Temperaturas.pop(1) 
                print(Dias,Temperaturas) 
                break
            
            elif Eliminar == Dias[2]:
              
                Dias.pop(2) 
                Temperaturas.pop(2) 
                print(Dias,Temperaturas) 
                break

            elif Eliminar == Dias[3]: 
              
                Dias.pop(3) 
                Temperaturas.pop(3) 
                print(Dias,Temperaturas) 
                break
            
            elif Eliminar == Dias[4]: 
              
                Dias.pop(4) 
                Temperaturas.pop(4) 
                print(Dias,Temperaturas) 
                break
                
            elif Eliminar == Dias[5]: 
                
                Dias.pop(5) 
                Temperaturas.pop(5) 
                print(Dias,Temperaturas)
                break

            elif Eliminar == Dias[6]: 
              
                Dias.pop(6) 
                Temperaturas.pop(6) 
                print(Dias,Temperaturas)  
                break
        else: 
          print(f"dato no encontrado no se puede eliminar") 
          break

    
def Listar(): 

    if Dias and Temperaturas:  

        print(F"Dias registrados actualmente----{Dias}") 

        print(f"Pormedio de temperatura de cada dia-----{Temperaturas}") 
    
    else: 
     print("datos inexistentes")
    

def Modificar(): 

    Dia_mod= str(input("ingrese el dia a modificar:  ")) 

    Dato_mod= str (input("ingrese temperatura mueva:  "))  

    for mod in range (0,len(Dias)): 

        if Dia_mod in Dias: 

            print(f"dia {Dia_mod} encontrado modificando dato") 

            if Dia_mod == Dias[0]:  
                Temperaturas.pop(0) 
                Temperaturas.insert(0,Dato_mod) 
                print("dato actualizado")  
                break

            elif Dia_mod == Dias[1]:  
                Temperaturas.pop(1) 
                Temperaturas.insert(1,Dato_mod) 
                print("dato actualizado") 
                break

            elif Dia_mod == Dias[2]:  
                Temperaturas.pop(2) 
                Temperaturas.insert(2,Dato_mod) 
                print("dato actualizado")
                break 

            elif Dia_mod == Dias[3]:  
                Temperaturas.pop(3) 
                Temperaturas.insert(3,Dato_mod) 
                print("dato actualizado")
                break 

            elif Dia_mod == Dias[4]:  
                Temperaturas.pop(4) 
                Temperaturas.insert(4,Dato_mod) 
                print("dato actualizado") 
                break

            elif Dia_mod == Dias[5]:  
                Temperaturas.pop(5) 
                Temperaturas.insert(5,Dato_mod) 
                print("dato actualizado")
                break 

            elif Dia_mod == Dias[6]:  
                Temperaturas.pop(6) 
                Temperaturas.insert(6,Dato_mod) 
                print("dato actualizado")
                break


def encapsular(): 

    print(f"Al seleccionar esta opcion no se podra, modificar, eliminar, ni ingresar nuevos datos") 
    var_control_finalbucle= str (input("desea encapsular SI o NO "))  
    var_control_finalbucle= var_control_finalbucle.upper()

    while var_control_finalbucle != "SI" and var_control_finalbucle !="NO": 
        print(f"dato ingresado {var_control_finalbucle} invalido reingrese la opcion ")
        var_control_finalbucle= str (input("desea encapsular SI o NO "))  
        var_control_finalbucle= var_control_finalbucle.upper() 

    if var_control_finalbucle == "SI":

        var_encap_dias= tuple(Dias) 

        var_encap_temperaturas= tuple(Temperaturas)   

        print(f"ahora los dias registrados {var_encap_dias} y sus temperaturas {var_encap_temperaturas} estan encapsulados")


    else:
        print(f"selecciono la opccion de no encapsular")




    

