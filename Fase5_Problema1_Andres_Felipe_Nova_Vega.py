def calcular_compromiso(duracion, clics):
    # Logica de Negocio: Clasificacion Alto
    if duracion > 180 and clics > 8:
        return "Alto"
    # Logica de Negocio: Clasificacion Bajo
    elif duracion < 60 or clics < 3:
        return "Bajo"
    # Logica de Negocio: Clasificacion Medio (todos los demas casos)
    else:
        return "Medio"

def main():
    # Datos Iniciales: Matriz con 6 filas para cubrir todos los casos de prueba
    # Formato de cada fila: [ID Cliente, Duracion (segundos), Eventos Clics]
    matriz_sesiones = [
        ["CLI-101", 200, 12],  # Cumple >180 y >8 -> Alto
        ["CLI-102", 45, 5],    # Cumple <60 (Duracion baja) -> Bajo
        ["CLI-103", 150, 2],   # Cumple <3 (Clics bajos) -> Bajo
        ["CLI-104", 120, 6],   # Caso intermedio -> Medio
        ["CLI-105", 190, 5],   # Duracion alta pero clics medios -> Medio
        ["CLI-106", 50, 1]     # Cumple ambas condiciones de bajo -> Bajo
    ]
    
    # Encabezado del informe de salida
    print("=" * 45)
    print(f"{'ID CLIENTE':<15} | {'CLASIFICACION FINAL':<20}")
    print("=" * 45)
    
    # Iteracion sobre la matriz para procesar y generar la salida
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        # Llamado al modulo de logica de negocio
        clasificacion = calcular_compromiso(duracion, clics)
        
        # Salida formateada en pantalla
        print(f"{id_cliente:<15} | {clasificacion:<20}")
        
    print("=" * 45)

if __name__ == "__main__":
    main()