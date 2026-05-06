print("ejercicio_5")  

var_ciclo=str(input("calcular porcentaje de hombres y mujeres SI o NO ")) 
var_ciclo=var_ciclo.upper() 
while var_ciclo !="SI" and var_ciclo!="NO":
    print("dato invalido volver a ingresar") 
    var_ciclo=str(input("calcular porcentaje de hombres y mujeres SI o NO ")) 
    var_ciclo=var_ciclo.upper()  

while var_ciclo=="SI": 

    inversion_1=int(input("cuanto invirtio la primera persona ")) 

    inversion_2=int(input("cuanto invirtio la segunda persona ")) 

    inversion_3=int(input("cuanto invirtio la tercera persona ")) 

    total_monetario= inversion_1+inversion_2+inversion_3

    porcentaje_persona1= (inversion_1*100)/total_monetario 
    porcentaje_persona2= (inversion_2*100)/total_monetario 
    porcentaje_persona3= (inversion_3*100)/total_monetario  

    print(f"su inversion fue de {inversion_1} su porcentaje es de {porcentaje_persona1}%") 

    print(f"su inversion fue de {inversion_2} su porcentaje es de {porcentaje_persona2}%") 

    print(f"su inversion fue de {inversion_3} su porcentaje es de {porcentaje_persona3}%")  


    var_ciclo=str(input("calcular porcentaje de hombres y mujeres SI o NO ")) 
    var_ciclo=var_ciclo.upper() 
    while var_ciclo !="SI" and var_ciclo!="NO":
        print("dato invalido volver a ingresar") 
        var_ciclo=str(input("calcular porcentaje de hombres y mujeres SI o NO ")) 
        var_ciclo=var_ciclo.upper()  

    
    

print(f"salio del programa seleciono la opcion{var_ciclo}")