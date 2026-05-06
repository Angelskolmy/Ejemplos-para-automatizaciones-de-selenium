print("calculadora de  nota final") 

var_ciclo=str(input("desea conocer su nota final SI o NO/// ")) 
var_ciclo=var_ciclo.upper() 
while var_ciclo!="SI" and var_ciclo!="NO":
    print("dato invaldio") 
    var_ciclo=str(input("desea conocer su nota final SI o NO/// ")) 
    var_ciclo=var_ciclo.upper()

while var_ciclo=="SI":
    #-promedio de 3 parciales previos---------------------------------
    P_parcial_1=float(input("primera nota parcial//// "))  

    P_parcial_2=float(input("Segundo nota parcial//// ")) 

    P_parcial_3=float(input("Tercera nota parcial//// "))  

    promedio_parcial=float( P_parcial_1+P_parcial_2+P_parcial_3)/3 
    #----------------------------------------------------------------

    #-inputs siguientes---------------------------------------------- 
    calificacion_p_final=float(input("calificacion parcial final/// ")) 

    calificacion_trabajofinal=float(input("cañificacion trabajo final/// "))
    #----------------------------------------------------------------

    #-operaciones----------------------------------------------------------- 

    Porcentaje_3notas=float(promedio_parcial*0.55) 

    porcentajes_pfinal=float(calificacion_p_final*0.30) 

    porcentajes_trabajofinal=float(calificacion_trabajofinal*0.15) 

    total_nota= (Porcentaje_3notas+porcentajes_pfinal+porcentajes_trabajofinal)

    #----------------------------------------------------------------------- 

    print(f"su promedio de parciales es de {promedio_parcial}----------------------porcentaje de nota 55% {Porcentaje_3notas}")   

    print(f"la calificacion de su parcial final es de {calificacion_p_final}-------porcentaje de nota 30% {porcentajes_pfinal}") 

    print(f"la calificacion de su trbajo final es de {calificacion_trabajofinal}---porcentaje de nota 15% {porcentajes_trabajofinal}") 

    print(f"su calificacion final es {total_nota}") 

    #-----------------------------------------------------------------------------------------------------------------------------------

    var_ciclo=str(input("desea conocer su nota final SI o NO/// ")) 
    var_ciclo=var_ciclo.upper()
    while var_ciclo!="SI" and var_ciclo!="NO":
        print("dato invaldio") 
        var_ciclo=str(input("desea conocer su nota final SI o NO/// ")) 
        var_ciclo=var_ciclo.upper()

print(f"seleciono la opcion {var_ciclo} salio del programa")