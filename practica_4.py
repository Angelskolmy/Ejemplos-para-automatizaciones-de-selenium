print("ejercicio numero 4 porcentaje pobklacion") 

var_ciclo=str(input("calcular porcentaje de hombres y mujeres SI o NO ")) 
var_ciclo=var_ciclo.upper() 
while var_ciclo !="SI" and var_ciclo!="NO":
    print("dato invalido volver a ingresar") 
    var_ciclo=str(input("calcular porcentaje de hombres y mujeres SI o NO ")) 
    var_ciclo=var_ciclo.upper()  

while var_ciclo=="SI":  

    Cantidad_estudiantes=int(input("cuantos estudiantes ahi en su clase ")) 

    #--------------------------------------------------------------------------------------------------------------------------

    cantidad_hombres=int(input("cuantos hombres hay en su salon ")) 
    while cantidad_hombres> Cantidad_estudiantes: 
        print(f"la cantidad de hombres {cantidad_hombres} no puede ser mayor al total de estudiantes{Cantidad_estudiantes}") 
        cantidad_hombres=int(input("cuantas hombres hay en su salon ")) 
    
    #--------------------------------------------------------------------------------------------------------------------------  

    #--------------------------------------------------------------------------------------------------------------------------

    cantidad_mujeres=int(input("cuantas mujeres hay en su salon ")) 
    while cantidad_mujeres> Cantidad_estudiantes and cantidad_mujeres>cantidad_hombres: 
        print(f"la cantidad de mujeress {cantidad_mujeres} no puede ser mayor al total de estudiantes{Cantidad_estudiantes}") 
        cantidad_hombres=int(input("cuantas mujeres hay en su salon "))  

    #-------------------------------------------------------------------------------------------------------------------------- 

    #porcentajes--------------------------------------------------------------------------------------------------------------- 

    porcentaje_h=int(cantidad_hombres*100)/Cantidad_estudiantes 

    porcentaje_m=int(cantidad_mujeres*100 )/Cantidad_estudiantes

    #-------------------------------------------------------------------------------------------------------------------------- 

    print(f"el porcentaje de hombres es de {porcentaje_h}%") 

    print(f"el porcentaje de mujeres es de {porcentaje_m}%")  

    #repeticion bucle---------------------------------------------------------------------------------------------------------

    var_ciclo=str(input("calcular porcentaje de hombres y mujeres SI o NO")) 
    var_ciclo=var_ciclo.upper() 
    while var_ciclo !="SI" and var_ciclo!="NO":
        print("dato invalido volver a ingresar") 
        var_ciclo=str(input("calcular porcentaje de hombres y mujeres SI o NO")) 
        var_ciclo=var_ciclo.upper()  

    #--------------------------------------------------------------------------------------------------------------------------
    

print(f"salio del programa seleciono la opcion{var_ciclo}")