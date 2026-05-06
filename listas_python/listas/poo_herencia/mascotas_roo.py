#duplicar las clases para perro y gato, preguntar si es perro o gato en cada metodo, buscar listar elminar ingresar, 


perros=[] 

gatos=[]


class mejor_amigo:  

    def __init__(self,name_dueño=0,ID_dueño=0,name_mascota=0,edad_mascota=0,comida_mascota=0): 

        
        self.name_dueño=name_dueño 

        self.ID_dueño=ID_dueño 

        self.name_mascota=name_mascota 

        self.edad_mascota=edad_mascota 

        self.comida_mascota=comida_mascota 


class canido (mejor_amigo):  

    def __init__(self, name_dueño=0, ID_dueño=0, name_mascota=0, edad_mascota=0, comida_mascota=0,shampo=0,buscar_perro=0,deletear_perro=0):
        super().__init__(name_dueño, ID_dueño, name_mascota, edad_mascota, comida_mascota)  

        self.shampo=shampo
        self.buscar_perro=buscar_perro 
        self.deletear_perro=deletear_perro 

    def imprimir_can (self): 

        print("----------------------------------------------------------------") 

        print(f"nombre del dueño---------{self.name_dueño}") 
        print(f"ID del dueño---------------{self.ID_dueño}")  
        print(f"nombre del perro--------{self.name_mascota}") 
        print(f"Edad del perro-------{self.edad_mascota}") 
        print(f"comida favorita------{self.comida_mascota}") 
        print(f"shampo de preferencia de tu perro---{self.shampo}")


        print("----------------------------------------------------------------")  

    def busqueda_p(self):  

        for wolf in perros: 

            if wolf.ID_dueño == self.buscar_perro:  

                wolf.imprimir_can()  

                break
            
            else: 
                print("no encontrado")   

    def eliminar_p (self): 

        for warwick in perros: 

            if warwick.ID_dueño == self.deletear_perro: 

                print("dato encontrado") 
                perros.remove(warwick) 
                print("mascota eliminada") 
                break
            else: 
                print("no encontrado")

    

    
            



class felino (mejor_amigo):  

    def __init__(self, name_dueño=0, ID_dueño=0, name_mascota=0, edad_mascota=0, comida_mascota=0,altura_cama=0,buscar_gato=0,deletar_gato=0):
        super().__init__(name_dueño, ID_dueño, name_mascota, edad_mascota, comida_mascota)

        self.altura_cama=altura_cama 
        self.buscar_gato=buscar_gato 
        self.deletar_gato=deletar_gato 

    def imprimir_felin (self): 

        print("----------------------------------------------------------------") 

        print(f"nombre del dueño---------{self.name_dueño}") 
        print(f"ID del dueño---------------{self.ID_dueño}")  
        print(f"nombre del perro--------{self.name_mascota}") 
        print(f"Edad del perro-------{self.edad_mascota}") 
        print(f"comida favorita------{self.comida_mascota}") 
        print(f"altura de la cama del gato-----{self.altura_cama} m")


        print("----------------------------------------------------------------")  

    
    def busqueda_g(self):  

        for leo in gatos: 

            if leo.ID_dueño == self.buscar_gato:  

                leo.imprimir_felin()  

                break
            
            else: 
                print("no encontrado")  

    def eliminar_g (self): 

        for leonidas in gatos: 

            if leonidas.ID_dueño == self.deletar_gato:  

                print("dato encontrado")  
                gatos.remove(leonidas) 
                print("mascota eliminada")  
                break
            else: 
                print("no encontrado")

                


    
def añadir (): 

    gato_perro= str (input(" es un perro o un gato: ")).lower()

    while gato_perro != "perro" and gato_perro != "gato": 
        print("dato invalido/ni es gato ni perro")
        gato_perro= str (input(" es un perro o un gato: ")).lower()  

    

    if gato_perro == "perro": 
        
        cantidad= int(input(" cuantos va a registrar: ")) 

        while cantidad<0: 
            print("dato invalido")
            cantidad= int(input(" cuantos va a registrar: ")) 

        for lobo in range (1,cantidad+1,1): 
            print(f"---------------------------Mascota {lobo}---------------------------------") 

            Dueño_p= str (input("ingrese el nombre del dueño: ")) 

            id_dueño_p= int(input("ingrese el id del dueño: ")) 
            while id_dueño_p<1000 or id_dueño_p>10000: 
                print("dato invalido/un id solo puede tener combinaciones de 4 numeros")  
                id_dueño_p= int(input("ingrese el id del dueño: ")) 
            
            nombre_perro= str (input("ingrese nombre de su mascota: ")) 

            Edad_mascota_p= int(input("ingrese la edad de su mascota: ")) 
            while Edad_mascota_p<0: 
                print("dato invalido")
                Edad_mascota_p= int(input("ingrese la edad de su mascota: ")) 

            alimentacion_p= str (input("ingrese la comida favorita de su mascota: ")) 

            chanpu= str (input("ingrese el champu que usa su perro: ")) 

            canino_mascota= canido (name_dueño=Dueño_p,ID_dueño=id_dueño_p,name_mascota=nombre_perro,edad_mascota=Edad_mascota_p,comida_mascota=alimentacion_p,shampo=chanpu)
            canino_mascota.imprimir_can()

            print("---------------------------------------------------------------------------") 

            perros.append(canino_mascota) 
           

    elif gato_perro == "gato":  

        cantidad_g= int(input(" cuantos va a registrar: ")) 

        while cantidad_g<0: 
            print("dato invalido")
            cantidad_g= int(input(" cuantos va a registrar: "))  

        for leon in range (1,cantidad_g+1,1):  

            print(f"---------------------------Mascota {leon}---------------------------------") 

            Dueño_g= str (input("ingrese el nombre del dueño: ")) 

            id_dueño_g= int(input("ingrese el id del dueño: ")) 
            while id_dueño_g<1000 or id_dueño_g>10000: 
                print("dato invalido/un id solo puede tener combinaciones de 4 numeros")  
                id_dueño_g= int(input("ingrese el id del dueño: ")) 
            
            nombre_gato= str (input("ingrese nombre de su mascota: ")) 

            Edad_mascota_g= int(input("ingrese la edad de su mascota: ")) 
            while Edad_mascota_g<0: 
                print("dato invalido")
                Edad_mascota_g= int(input("ingrese la edad de su mascota: ")) 

            alimentacion_g= str (input("ingrese la comida favorita de su mascota: ")) 

            comodidad= int (input("a que altura le gusta dormir a tu gato "))  

            while comodidad <0:
                print("dato invalido") 
                comodidad= int (input("a que altura le gusta dormir a tu gato ")) 

            felinit_mascota= felino(name_dueño=Dueño_g,ID_dueño=id_dueño_g,name_mascota=nombre_gato,edad_mascota=Edad_mascota_g,comida_mascota=alimentacion_g, altura_cama=comodidad)

            felinit_mascota.imprimir_felin() 

            gatos.append(felinit_mascota)
            
            

            print("---------------------------------------------------------------------------") 

def buscar_general ():  

    gato_perro2= str (input(" es un perro o un gato: ")).lower()

    while gato_perro2 != "perro" and gato_perro2 != "gato": 
        print("dato invalido/ni es gato ni perro")
        gato_perro2= str (input(" es un perro o un gato: ")).lower() 


    if gato_perro2=="perro":  

        idd= int(input("ingrese el id del dueño a buscar: ")) 
        while idd<1000 or idd>10000: 
            print("dato invalido/un id solo puede tener combinaciones de 4 numeros")  
            idd= int(input("ingrese el id del dueño a buscar: ")) 

        finder_perro= canido(buscar_perro=idd) 
        finder_perro.busqueda_p()

    elif gato_perro2=="gato": 

        idd2= int(input("ingrese el id del dueño a buscar: ")) 
        while idd2<1000 or idd2>10000: 
            print("dato invalido/un id solo puede tener combinaciones de 4 numeros")  
            idd2= int(input("ingrese el id del dueño a buscar: ")) 

        finder_gato= felino(buscar_gato=idd2) 

        finder_gato.busqueda_g()

def delete (): 

    gato_perro3= str (input(" es un perro o un gato: ")).lower()

    while gato_perro3 != "perro" and gato_perro3 != "gato": 
        print("dato invalido/ni es gato ni perro")
        gato_perro3= str (input(" es un perro o un gato: ")).lower()



    if gato_perro3=="perro":  

        idd4= int(input("ingrese el id del dueño a buscar: ")) 
        while idd4<1000 or idd4>10000: 
            print("dato invalido/un id solo puede tener combinaciones de 4 numeros")  
            idd4= int(input("ingrese el id del dueño a buscar: ")) 

        tdeleter_perro= canido(deletear_perro=idd4) 
        tdeleter_perro.eliminar_p()

    elif gato_perro3=="gato": 

        idd3= int(input("ingrese el id del dueño a buscar: ")) 
        while idd3<1000 or idd3>10000: 
            print("dato invalido/un id solo puede tener combinaciones de 4 numeros")  
            idd3= int(input("ingrese el id del dueño a buscar: ")) 

        tdeleter_gato= felino(deletar_gato=idd3)

        tdeleter_gato.eliminar_g()

def listar ():  

    gato_perro5= str (input(" es un perro o un gato: ")).lower()

    while gato_perro5 != "perro" and gato_perro5 != "gato": 
        print("dato invalido/ni es gato ni perro")
        gato_perro5= str (input(" es un perro o un gato: ")).lower()



    if gato_perro5=="perro":   

        tamaño_global= len(perros)  

        if tamaño_global>0: 

            for r in perros: 
                r.imprimir_can() 
        elif tamaño_global<0: 
            print("lista vacia")

    
    elif gato_perro5=="gato":  

        tamaño_global= len(gatos) 

        if tamaño_global>0: 

                for xr in gatos: 
                    xr.imprimir_felin() 

        elif tamaño_global<0: 
                print("lista vacia")


        


    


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
       
       añadir ()

    elif ingresar== 2: 
        buscar_general ()

    elif ingresar== 3: 
       delete ()

    elif ingresar== 4: 
       listar ()

   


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