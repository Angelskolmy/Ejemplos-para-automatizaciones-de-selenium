# nota de desarrollador:  se requiere que primero se ingrese un admin dado a que el primer rol no tiene 
# la opccion de ingresar datos, por lo que si se elige en la primera iteracion no se podra buscar ni
# listar// ayudaaa no se me ocurre nada para este problema -(;-;)-  


#listas------------------------------------------------------- 
from funciones_problema_principal import * 

#----------------------------------------------------------------- 

Contraseña=["ADmin1230","Invitado4568"]

print(''' 
     
    .1-invitado
    .2-administrador 
    .0-salir 

''')   

var_usuario= int (input("ingrese numero de opcion deseada: ")) 

while var_usuario < 0 or var_usuario > 2: 
    print("dato invalido") 
    var_usuario= int (input("ingrese numero de opcion deseada: "))  

while var_usuario>=1 and var_usuario<=2:  
 
    if var_usuario == 1:  


        var_contraseña= str(input("contraseña: ")) 

        while var_contraseña != Contraseña[1]:  
            print("contraseña incorrecta") 
            var_contraseña= str(input("contraseña: ")) 

        while var_contraseña == Contraseña[1]: 

            print("menu temperatura") 
            print(''' 
            
            1. buscar 
            2. listar 
            0.salir
    
            ''')

        
            var_opcion_2= int (input("ingrese opcion ")) 

            while var_opcion_2<0 or var_opcion_2>2: 
                print("dato invalido vuelva a ingresar") 
                var_opcion_2= int (input("ingrese opcion ")) 


            while var_opcion_2>=1 and var_opcion_2<=2:  

                if var_opcion_2 == 1: 
                    Buscar() 

                elif var_opcion_2 == 2: 
                    Listar()

                print(''' 
            
                1. buscar 
                2. listar 
                0.salir
        
                ''')

            
                var_opcion_2= int (input("ingrese opcion ")) 

                while var_opcion_2<0 or var_opcion_2>2: 
                    print("dato invalido vuelva a ingresar") 
                    var_opcion_2= int (input("ingrese opcion ")) 

            else:
                print(f"selecciono la opcion de salir del programa {var_opcion_2}") 
                break 
                
 

    


    elif var_usuario == 2: 

        var_contraseña= str(input("contraseña: "))  

        while var_contraseña != Contraseña[0]: 
            print("contraseña incorrecta") 
            var_contraseña= str(input("contraseña: "))

        while var_contraseña == Contraseña[0]:  

            print("menu temperaturas") 
            print('''
                1-ingresar 
                2-Buscar 
                3-eliminar 
                4-listar 
                5-modificar 
                6-encapsular
                0-salir
            ''')  
            var_opcion=int(input("opcion deseada/// "))  
            while var_opcion<0 or var_opcion>6: 
                print("opcion invalida") 
                var_opcion=int(input("opcion deseada/// "))  

            #ciclo principal-------------------------------------------------------------------
            while var_opcion>=1 and var_opcion<=6:  

                if var_opcion == 1: 
                    ingresar() 

                elif var_opcion == 2: 
                    Buscar()

                elif var_opcion == 3: 
                    Eliminar()  
                
                elif var_opcion == 4:
                    Listar()
                
                elif var_opcion == 5: 
                    Modificar() 

                elif var_opcion == 6: 
                    encapsular() 

                
                print("menu temperaturas")  
                print('''
                    1-ingresar 
                    2-Buscar 
                    3-eliminar 
                    4-listar 
                    5-modificar
                    6-encapsular 
                    0-salir
                ''')   

                var_opcion=int(input("opcion deseada/// "))  
                while var_opcion<0 or var_opcion>6: 
                    print("opcion invalida") 
                    var_opcion=int(input("opcion deseada/// ")) 

            else: 
                print(f"salio del programa seleccion la opcion {var_opcion}")    
                break 

    print(''' 
    
    .1-invitado
    .2-administrador 
    .0-salir 

    ''')   

    var_usuario= int (input("ingrese numero de opcion deseada: ")) 

    while var_usuario < 0 or var_usuario > 2: 
        print("dato invalido") 
        var_usuario= int (input("ingrese numero de opcion deseada: "))

print("programa cerrado") 
    

       













        



