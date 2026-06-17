 

import csv
import os
import sys

 
def limpiar_entrada(entrada):
    
    return entrada.strip()


def validar_entero_positivo(valor, campo_nombre):
    
    try:
        numero = int(valor)
        if numero <= 0:
            print(f"❌ Error: {campo_nombre} debe ser mayor a 0.")
            return None
        return numero
    except ValueError:
        print(f"❌ Error: {campo_nombre} debe ser un número válido.")
        return None


def validar_no_vacio(valor, campo_nombre):
    
    valor_limpio = limpiar_entrada(valor)
    if not valor_limpio:
        print(f"❌ Error: {campo_nombre} no puede estar vacío.")
        return None
    return valor_limpio


def mostrar_pais(pais):
    
    print(f"\n📍 {pais['nombre'].upper()}")
    print(f"   Población: {pais['poblacion']:,}")
    print(f"   Superficie: {pais['superficie']:,} km²")
    print(f"   Continente: {pais['continente']}")


def pausar():
     
    input("\n⏎ Presiona Enter para continuar...")


def limpiar_pantalla():
     
    os.system('clear' if os.name == 'posix' else 'cls')


 

def cargar_datos(ruta_csv):
     
    paises = []
    try:
        with open(ruta_csv, 'r', encoding='utf-8') as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                pais = {
                    'nombre': fila['nombre'],
                    'poblacion': int(fila['poblacion']),
                    'superficie': int(fila['superficie']),
                    'continente': fila['continente']
                }
                paises.append(pais)
        print(f"✅ Se cargaron {len(paises)} países correctamente.")
    except FileNotFoundError:
        print(f"⚠️  Archivo {ruta_csv} no encontrado. Iniciando con lista vacía.")
    except Exception as e:
        print(f"❌ Error al cargar datos: {e}")
    
    return paises


def guardar_datos(paises, ruta_csv):
     
    try:
        with open(ruta_csv, 'w', newline='', encoding='utf-8') as archivo:
            campos = ['nombre', 'poblacion', 'superficie', 'continente']
            escritor = csv.DictWriter(archivo, fieldnames=campos)
            escritor.writeheader()
            escritor.writerows(paises)
        print("✅ Datos guardados correctamente.")
    except Exception as e:
        print(f"❌ Error al guardar datos: {e}")


def buscar_por_nombre(paises, nombre):
     
    nombre_lower = nombre.lower()
    resultados = [
        pais for pais in paises 
        if nombre_lower in pais['nombre'].lower()
    ]
    return resultados


def filtrar_por_continente(paises, continente):
     
    continente_lower = continente.lower()
    return [
        pais for pais in paises 
        if pais['continente'].lower() == continente_lower
    ]


def filtrar_por_poblacion(paises, poblacion_min, poblacion_max):
     
    return [
        pais for pais in paises 
        if poblacion_min <= pais['poblacion'] <= poblacion_max
    ]


def filtrar_por_superficie(paises, superficie_min, superficie_max):
   
    return [
        pais for pais in paises 
        if superficie_min <= pais['superficie'] <= superficie_max
    ]


def ordenar_por_nombre(paises, descendente=False):
     
    return sorted(paises, key=lambda p: p['nombre'], reverse=descendente)


def ordenar_por_poblacion(paises, descendente=False):
     
    return sorted(paises, key=lambda p: p['poblacion'], reverse=descendente)


def ordenar_por_superficie(paises, descendente=False):
    
    return sorted(paises, key=lambda p: p['superficie'], reverse=descendente)


def calcular_estadisticas(paises):
   
    if not paises:
        return None
    
    poblaciones = [p['poblacion'] for p in paises]
    superficies = [p['superficie'] for p in paises]
    
    # País con mayor y menor población
    pais_mayor_poblacion = max(paises, key=lambda p: p['poblacion'])
    pais_menor_poblacion = min(paises, key=lambda p: p['poblacion'])
    
    # Contar por continente
    continentes = {}
    for pais in paises:
        continente = pais['continente']
        continentes[continente] = continentes.get(continente, 0) + 1
    
    stats = {
        'total_paises': len(paises),
        'mayor_poblacion': pais_mayor_poblacion,
        'menor_poblacion': pais_menor_poblacion,
        'promedio_poblacion': sum(poblaciones) // len(poblaciones),
        'promedio_superficie': sum(superficies) // len(superficies),
        'continentes': continentes
    }
    
    return stats


def agregar_pais(paises, nombre, poblacion, superficie, continente, ruta_csv):
     
    
    if buscar_por_nombre(paises, nombre):
        print(f"❌ El país '{nombre}' ya existe.")
        return False
    
    nuevo_pais = {
        'nombre': nombre,
        'poblacion': poblacion,
        'superficie': superficie,
        'continente': continente
    }
    paises.append(nuevo_pais)
    guardar_datos(paises, ruta_csv)
    print(f"✅ País '{nombre}' agregado correctamente.")
    return True


def actualizar_pais(paises, nombre, poblacion, superficie, ruta_csv):
      
    resultados = buscar_por_nombre(paises, nombre)
    
    if not resultados:
        print(f"❌ País '{nombre}' no encontrado.")
        return False
    
    if len(resultados) > 1:
        print("⚠️  Se encontraron múltiples coincidencias. Usa un nombre más específico.")
        return False
    
    pais = resultados[0]
    
    if poblacion is not None:
        pais['poblacion'] = poblacion
    if superficie is not None:
        pais['superficie'] = superficie
    
    guardar_datos(paises, ruta_csv)
    print(f"✅ País '{nombre}' actualizado correctamente.")
    return True


def mostrar_todos(paises):
     
    if not paises:
        print("❌ No hay países para mostrar.")
        return
    
    for pais in paises:
        mostrar_pais(pais)


 

def mostrar_menu_principal():
    """Muestra el menú principal."""
    limpiar_pantalla()
    print("=" * 60)
    print("🌍 GESTOR DE INFORMACIÓN DE PAÍSES".center(60))
    print("=" * 60)
    print("\n1.  ➕ Agregar un país")
    print("2.  ✏️  Actualizar datos de un país")
    print("3.  🔍 Buscar país por nombre")
    print("4.  📊 Filtrar países")
    print("5.  📈 Ordenar países")
    print("6.  📉 Ver estadísticas")
    print("7.  📋 Mostrar todos los países")
    print("8.  ❌ Salir")
    print("\n" + "=" * 60)


def menu_agregar_pais(paises, ruta_csv):
     
    print("\n--- AGREGAR NUEVO PAÍS ---\n")
    
    nombre = validar_no_vacio(input("Nombre del país: "), "Nombre")
    if not nombre:
        return
    
    poblacion = validar_entero_positivo(input("Población: "), "Población")
    if poblacion is None:
        return
    
    superficie = validar_entero_positivo(input("Superficie (km²): "), "Superficie")
    if superficie is None:
        return
    
    continente = validar_no_vacio(input("Continente: "), "Continente")
    if not continente:
        return
    
    agregar_pais(paises, nombre, poblacion, superficie, continente, ruta_csv)
    pausar()


def menu_actualizar_pais(paises, ruta_csv):
   
    print("\n--- ACTUALIZAR PAÍS ---\n")
    
    nombre = validar_no_vacio(input("Nombre del país a actualizar: "), "Nombre")
    if not nombre:
        return
    
    print("\n¿Qué deseas actualizar?")
    print("1. Población")
    print("2. Superficie")
    print("3. Ambos")
    
    opcion = input("Opción (1-3): ").strip()
    
    poblacion_nueva = None
    superficie_nueva = None
    
    if opcion in ['1', '3']:
        poblacion_nueva = validar_entero_positivo(input("Nueva población: "), "Población")
        if poblacion_nueva is None:
            return
    
    if opcion in ['2', '3']:
        superficie_nueva = validar_entero_positivo(input("Nueva superficie (km²): "), "Superficie")
        if superficie_nueva is None:
            return
    
    actualizar_pais(paises, nombre, poblacion_nueva, superficie_nueva, ruta_csv)
    pausar()


def menu_buscar(paises):
    
    print("\n--- BUSCAR PAÍS ---\n")
    
    nombre = validar_no_vacio(input("Nombre (parcial o completo): "), "Nombre")
    if not nombre:
        return
    
    resultados = buscar_por_nombre(paises, nombre)
    
    if not resultados:
        print(f"\n❌ No se encontraron países con '{nombre}'.")
    else:
        print(f"\n✅ Se encontraron {len(resultados)} resultado(s):\n")
        for pais in resultados:
            mostrar_pais(pais)
    
    pausar()


def menu_filtrar(paises):
     
    print("\n--- FILTRAR PAÍSES ---\n")
    print("1. Por continente")
    print("2. Por rango de población")
    print("3. Por rango de superficie")
    
    opcion = input("\nOpción (1-3): ").strip()
    
    if opcion == '1':
        continente = validar_no_vacio(input("\nContinente: "), "Continente")
        if not continente:
            return
        
        resultados = filtrar_por_continente(paises, continente)
        
        if not resultados:
            print(f"\n❌ No hay países en {continente}.")
        else:
            print(f"\n✅ Países en {continente}:\n")
            for pais in resultados:
                mostrar_pais(pais)
    
    elif opcion == '2':
        poblacion_min = validar_entero_positivo(input("\nPoblación mínima: "), "Población mínima")
        if poblacion_min is None:
            return
        
        poblacion_max = validar_entero_positivo(input("Población máxima: "), "Población máxima")
        if poblacion_max is None:
            return
        
        if poblacion_min > poblacion_max:
            print("❌ La población mínima no puede ser mayor que la máxima.")
            return
        
        resultados = filtrar_por_poblacion(paises, poblacion_min, poblacion_max)
        
        if not resultados:
            print(f"\n❌ No hay países en ese rango.")
        else:
            print(f"\n✅ Países con población entre {poblacion_min:,} y {poblacion_max:,}:\n")
            for pais in resultados:
                mostrar_pais(pais)
    
    elif opcion == '3':
        superficie_min = validar_entero_positivo(input("\nSuperficie mínima (km²): "), "Superficie mínima")
        if superficie_min is None:
            return
        
        superficie_max = validar_entero_positivo(input("Superficie máxima (km²): "), "Superficie máxima")
        if superficie_max is None:
            return
        
        if superficie_min > superficie_max:
            print("❌ La superficie mínima no puede ser mayor que la máxima.")
            return
        
        resultados = filtrar_por_superficie(paises, superficie_min, superficie_max)
        
        if not resultados:
            print(f"\n❌ No hay países en ese rango.")
        else:
            print(f"\n✅ Países con superficie entre {superficie_min:,} y {superficie_max:,} km²:\n")
            for pais in resultados:
                mostrar_pais(pais)
    
    else:
        print("❌ Opción inválida.")
    
    pausar()


def menu_ordenar(paises):
     
    print("\n--- ORDENAR PAÍSES ---\n")
    print("1. Por nombre")
    print("2. Por población")
    print("3. Por superficie")
    
    opcion = input("\nOpción (1-3): ").strip()
    
    print("\n¿Orden?")
    print("1. Ascendente")
    print("2. Descendente")
    orden = input("Opción (1-2): ").strip() == '2'
    
    resultados = []
    
    if opcion == '1':
        resultados = ordenar_por_nombre(paises, orden)
    elif opcion == '2':
        resultados = ordenar_por_poblacion(paises, orden)
    elif opcion == '3':
        resultados = ordenar_por_superficie(paises, orden)
    else:
        print("❌ Opción inválida.")
        pausar()
        return
    
    print(f"\n✅ Países ordenados:\n")
    for pais in resultados:
        mostrar_pais(pais)
    
    pausar()


def menu_estadisticas(paises):
    
    print("\n--- ESTADÍSTICAS ---\n")
    
    stats = calcular_estadisticas(paises)
    
    if not stats:
        print("❌ No hay datos para calcular estadísticas.")
        pausar()
        return
    
    print(f"📊 Total de países: {stats['total_paises']}")
    print(f"\n🏆 País con mayor población:")
    print(f"   {stats['mayor_poblacion']['nombre']}: {stats['mayor_poblacion']['poblacion']:,}")
    
    print(f"\n📉 País con menor población:")
    print(f"   {stats['menor_poblacion']['nombre']}: {stats['menor_poblacion']['poblacion']:,}")
    
    print(f"\n📈 Promedio de población: {stats['promedio_poblacion']:,}")
    print(f"📏 Promedio de superficie: {stats['promedio_superficie']:,} km²")
    
    print(f"\n🌍 Cantidad de países por continente:")
    for continente, cantidad in sorted(stats['continentes'].items()):
        print(f"   {continente}: {cantidad}")
    
    pausar()


 
def main():
    
    ruta_csv = 'paises.csv'
    paises = cargar_datos(ruta_csv)
    
    while True:
        mostrar_menu_principal()
        opcion = input("Selecciona una opción (1-8): ").strip()
        
        if opcion == '1':
            menu_agregar_pais(paises, ruta_csv)
        elif opcion == '2':
            menu_actualizar_pais(paises, ruta_csv)
        elif opcion == '3':
            menu_buscar(paises)
        elif opcion == '4':
            menu_filtrar(paises)
        elif opcion == '5':
            menu_ordenar(paises)
        elif opcion == '6':
            menu_estadisticas(paises)
        elif opcion == '7':
            limpiar_pantalla()
            print("\n--- TODOS LOS PAÍSES ---\n")
            mostrar_todos(paises)
            pausar()
        elif opcion == '8':
            print("\n👋 ¡Hasta luego!")
            sys.exit()
        else:
            print("❌ Opción no válida. Intenta de nuevo.")
            pausar()


if __name__ == "__main__":
    main()