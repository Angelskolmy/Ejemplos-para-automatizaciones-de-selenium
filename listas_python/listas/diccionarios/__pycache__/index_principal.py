from funciones_indexp import*

print(" registro de personas ") 

print('''

    1.consultar 
    2.buscar 
    3.eliminar 
    4.listar 
    0.salir
''')  

opcion_var=int(input("ingrese opcion:  ")) 

while opcion_var<0 or opcion_var>4: 
    print("dato invalido ingrese nuevamente") 
    opcion_var=int(input("ingrese opcion:  ")) 

while opcion_var>=1 and opcion_var<=4:  

    if opcion_var==1:  
        consultar ()

    elif opcion_var==2: 
        Buscar ()

    elif opcion_var==3: 
        Eliminar ()

    elif opcion_var==4: 
        listar () 

    
    print('''

    1.consultar 
    2.buscar 
    3.eliminar 
    4.listar 
    0.salir
    ''')  

    opcion_var=int(input("ingrese opcion:  ")) 

    while opcion_var<0 or opcion_var>4: 
        print("dato invalido ingrese nuevamente") 
        opcion_var=int(input("ingrese opcion:  ")) 

print("salio del programa")






