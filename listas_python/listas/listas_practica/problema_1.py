lista=[]  
pocicion=[]

for x in range(0,5):  
    numero= int(input("ingrese un numero ")) 
    lista.append(numero)  

busqueda=int(input("numero a buscar ")) 

contador_rp=0

for y in range(0,len(lista),1): 

    if busqueda==lista[y]:  
        var= lista.index(busqueda)
        print(f"numero {busqueda} encontrado en lista en la pocision {var}")     
        contador_rp+=1  

if contador_rp==2: 
    print("ghj")



     


    


        
