# 🌍 Gestor de Información de Países

**Proyecto académico de Programación 1**  
Autor(a): [Tu nombre]  
Institución: Tecnicatura Universitaria en Programación  
Fecha: Junio 2024

---

## 📋 Descripción

Sistema de gestión de información sobre países desarrollado en Python 3.x. Permite cargar, buscar, filtrar, ordenar y analizar datos de países usando estructuras de datos como listas, diccionarios y archivos CSV.

**Conceptos aplicados:**
- Listas y diccionarios
- Funciones modularizadas
- Lectura/escritura de archivos CSV
- Estructuras condicionales y repetitivas
- Algoritmos de búsqueda, filtrado y ordenamiento
- Estadísticas básicas

---

## 🚀 Instalación y Uso

### Requisitos
- Python 3.8 o superior
- Sistema operativo: Windows, macOS o Linux

### Ejecución

```bash
# 1. Navegar al directorio del proyecto
cd proyecto_paises

# 2. Ejecutar la aplicación
python main.py
```

---

## 📊 Ejemplo de Uso

### Inicio del programa
```
============================================================
       🌍 GESTOR DE INFORMACIÓN DE PAÍSES
============================================================

1.  ➕ Agregar un país
2.  ✏️  Actualizar datos de un país
3.  🔍 Buscar país por nombre
4.  📊 Filtrar países
5.  📈 Ordenar países
6.  📉 Ver estadísticas
7.  📋 Mostrar todos los países
8.  ❌ Salir

============================================================
Selecciona una opción (1-8): 
```

### Ejemplo 1: Agregar un país
```
--- AGREGAR NUEVO PAÍS ---

Nombre del país: Suecia
Población: 10490000
Superficie (km²): 450295
Continente: Europa
✅ País 'Suecia' agregado correctamente.
```

### Ejemplo 2: Buscar por nombre
```
--- BUSCAR PAÍS ---

Nombre (parcial o completo): Brasil

✅ Se encontraron 1 resultado(s):

📍 BRASIL
   Población: 213,993,437
   Superficie: 8,515,767 km²
   Continente: América
```

### Ejemplo 3: Filtrar por continente
```
--- FILTRAR PAÍSES ---

1. Por continente
2. Por rango de población
3. Por rango de superficie

Opción (1-3): 1

Continente: Asia

✅ Países en Asia:

📍 JAPÓN
   Población: 125,800,000
   Superficie: 377,975 km²
   Continente: Asia

📍 INDIA
   Población: 1,417,173,173
   Superficie: 3,287,263 km²
   Continente: Asia
   
[...]
```

### Ejemplo 4: Ver estadísticas
```
--- ESTADÍSTICAS ---

📊 Total de países: 15

🏆 País con mayor población:
   India: 1,417,173,173

📉 País con menor población:
   Australia: 26,572,793

📈 Promedio de población: 239,695,475
📏 Promedio de superficie: 2,951,458 km²

🌍 Cantidad de países por continente:
   América: 4
   Asia: 4
   Europa: 3
   África: 3
   Oceanía: 1
```

---

## 📁 Estructura del Proyecto

```
proyecto_paises/
├── main.py                    # Programa completo (archivo único)
├── paises.csv                # Dataset de países
├── README.md                 # Este archivo
├── Informe_Tecnico.pdf       # Documentación teórica
└── .gitignore               # Archivos a ignorar en Git
```

**Nota:** Todo el código está contenido en un único archivo `main.py` bien organizado en secciones:
- Funciones auxiliares (validaciones y formato)
- Funciones de gestión de datos (carga, búsqueda, filtrado)
- Menús interactivos
- Función principal

---

## 💾 Formato del archivo CSV

```
nombre,poblacion,superficie,continente
Argentina,45376763,2780400,América
Japón,125800000,377975,Asia
Brasil,213993437,8515767,América
```

**Campos requeridos:**
- `nombre`: Nombre del país (string)
- `poblacion`: Número de habitantes (entero)
- `superficie`: Área en km² (entero)
- `continente`: Continente al que pertenece (string)

---

## 🔧 Funcionalidades

| Función | Descripción |
|---------|-------------|
| **Agregar país** | Crea un nuevo registro con validación |
| **Actualizar datos** | Modifica población o superficie |
| **Buscar por nombre** | Búsqueda parcial o exacta |
| **Filtrar por continente** | Lista países de un continente |
| **Filtrar por población** | Muestra países en un rango de población |
| **Filtrar por superficie** | Muestra países en un rango de superficie |
| **Ordenar** | Ordena por nombre, población o superficie |
| **Estadísticas** | Calcula promedios, máximos y mínimos |

---

## 📝 Validaciones Implementadas

- ✅ No se permiten campos vacíos
- ✅ Población y superficie deben ser números positivos
- ✅ No se pueden duplicar nombres de países
- ✅ Rango de población/superficie validado (mín ≤ máx)
- ✅ Búsquedas sin resultados manejadas correctamente
- ✅ Manejo de errores en lectura/escritura de CSV

---

## 🎯 Criterios de Diseño

### Modularización
Cada módulo tiene una responsabilidad clara:
- **main.py**: Interfaz de usuario
- **gestor_paises.py**: Lógica de datos
- **utilidades.py**: Funciones reutilizables

### Documentación
- Docstrings en todas las funciones
- Comentarios explicativos en secciones complejas
- Nombres descriptivos de variables

### Manejo de Errores
- Try/except para operaciones de archivo
- Validación de entrada del usuario
- Mensajes de error informativos

---

## 🐛 Solución de Problemas

**Problema:** El programa no encuentra el archivo `paises.csv`
```
Solución: Asegúrate de que paises.csv esté en el mismo directorio que main.py
```

**Problema:** Error de codificación al leer CSV
```
Solución: Verifica que el archivo CSV esté codificado en UTF-8
```

**Problema:** TypeError al ordenar
```
Solución: Asegúrate que población y superficie sean enteros en el CSV
```

---

## 📚 Recursos Utilizados

- [Documentación oficial de Python 3](https://docs.python.org/3/)
- [Módulo csv de Python](https://docs.python.org/3/library/csv.html)
- Apuntes de la materia Programación 1

---

## 📹 Video Demostrativo

[Insertar enlace al video en YouTube/Google Drive]

---

## 👤 Participación

- **Estudiante 1:** [Nombre] - Desarrollo del código base
- **Estudiante 2:** [Tu nombre] - Integración y documentación

---

## 📄 Licencia

Este proyecto es de uso académico exclusivo.
