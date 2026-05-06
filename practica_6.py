print("ejercicio 6") 

hora_inicio=int(input("hora de inicio/// ")) 
while hora_inicio>24: 
    print("el dia tiene 24 horas") 
    hora_inicio=int(input("hora de inicio/// "))  

minuto_inicio=int(input("minuto de inicio/// ")) 
while minuto_inicio>60: 
    print("una hora tiene 60 minutos")  
    minuto_inicio=int(input("minuto de inicio/// "))  

duracion_minutos=int(input("ingrese la duracion del evento en minutos// ")) 
while duracion_minutos<0: 
    print("dato invalido no puede haber tiempo negativo")  
    duracion_minutos=int(input("ingrese la duracion del evento en minutos// "))  

#operaciones---------------------------------------------------------------------- 

Hora_a_m= hora_inicio*60
total_minutos=(minuto_inicio+duracion_minutos+Hora_a_m) 
Conversion_m_A_h= total_minutos//60   
m_min= total_minutos % 60 
m_h= Conversion_m_A_h % 24

print(f"hora de inicio: {hora_inicio}:{minuto_inicio}") 
print(f"duracion: {duracion_minutos}") 
print(f"Hora de finalizacion: {m_h}:{m_min}")



    
