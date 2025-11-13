
def calcular_imc (peso_kg, estatura_m):
    """Calcula el IMC usando peso en kg y altura en metros."""  
    # Fórmula: IMC = peso / (altura * altura)
    imc =  imc = peso_kg / (estatura_m ** 2) 
    
    return round(imc, 2) #Redondea a dos decimales


peso = 70  # kg
altura = 1.75  # metros
resultado_imc = calcular_imc(peso, altura)
print(f"Tu IMC es: {resultado_imc}")

    
    

    
    
    
    