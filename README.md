# Sistema de Gestión de Arriendo de Equipamiento Deportivo

Proyecto Final – Evaluación 3  
**Asignatura:** Programación II  
**Institución:** Universidad Católica de Temuco  
**Fecha de Entrega:** 1 de Diciembre de 2026  

---

## 📋 Descripción del Proyecto

Aplicación de escritorio desarrollada en Python para la administración integral de arriendos de implementos deportivos. Permite gestionar categorías, inventario de equipos y clientes, controlar arriendos y devoluciones con validación estricta de stock transaccional, y visualizar reportes estadísticos gráficos. La persistencia de datos se maneja mediante SQLite y el ORM SQLAlchemy.

---

## 🛠️ Tecnologías y Librerías

- **Lenguaje:** Python 3.x
- **Persistencia & ORM:** SQLAlchemy, SQLite
- **Interfaz Gráfica (GUI):** Tkinter / ttk
- **Visualización & Gráficos:** Matplotlib
- **Patrón de Diseño:** Factory Method (creación y parametrización de tipos de equipamiento deportivo)

---

## 📁 Estructura del Proyecto

El código fuente está estructurado de manera modular siguiendo una separación de responsabilidades clara:

```text
.
├── base_datos/               # Configuración de base de datos y sesión ORM
│   ├── __init__.py
│   └── conexion.py           # Conexión SQLite y SessionLocal de SQLAlchemy
├── fabricas/                 # Implementación del patrón creacional Factory Method
│   └── __init__.py           # Fábricas para creación desacoplada de equipamiento
├── interfaz/                 # Capa de presentación visual (GUI con Tkinter)
│   ├── __init__.py
│   └── vistas/               # Ventanas, formularios y componentes de la UI
│       └── __init__.py
├── modelos/                  # Entidades y modelos del ORM (SQLAlchemy)
│   └── __init__.py           # Modelos: Categoria, Equipo, Cliente, Arriendo
├── nucleo/                   # Lógica central transversal, configuración y excepciones
│   ├── __init__.py
│   ├── configuracion.py      # Parámetros y constantes globales del sistema
│   └── excepciones.py        # Excepciones de negocio personalizadas
├── reportes/                 # Generación y renderizado de gráficos estadísticos
│   └── __init__.py           # Módulos para reportes con Matplotlib
├── servicios/                # Capa de servicios y reglas de negocio
│   └── __init__.py           # Control transaccional de stock, arriendos y validaciones
├── main.py                   # Punto de entrada principal de la aplicación
├── requirements.txt          # Dependencias y librerías del proyecto
└── README.md                 # Documentación del proyecto
```

---

## 🧱 Modelo de Datos

El sistema implementa las siguientes entidades principales mediante SQLAlchemy ORM:

1. **`Categoria`**
   - `id`: Clave primaria autoincremental.
   - `nombre`: Cadena de texto (único, obligatorio).
   - `descripcion`: Texto descriptivo.
   - *Relación:* Una categoría agrupa múltiples equipos (1 a N).

2. **`Equipo`**
   - `id`: Clave primaria autoincremental.
   - `nombre`: Nombre del implemento deportivo.
   - `categoria_id`: Clave foránea referenciando a `Categoria`.
   - `precio_diario`: Valor numérico (`> 0`).
   - `stock_total`: Cantidad total en inventario (`>= 0`).
   - `stock_disponible`: Unidades disponibles para arriendo (`>= 0`, `<= stock_total`).
   - *Relación:* Pertenece a una categoría; asociado a múltiples registros de arriendo.

3. **`Cliente`**
   - `id`: Clave primaria autoincremental.
   - `nombre`: Nombre completo del cliente.
   - `correo`: Correo electrónico (único, obligatorio).
   - `telefono`: Teléfono de contacto.
   - *Relación:* Un cliente puede registrar múltiples arriendos (1 a N).

4. **`Arriendo`**
   - `id`: Clave primaria autoincremental.
   - `equipo_id`: Clave foránea referenciando a `Equipo`.
   - `cliente_id`: Clave foránea referenciando a `Cliente`.
   - `fecha_inicio`: Fecha de inicio del arriendo.
   - `fecha_fin_prevista`: Fecha estimada de entrega (`>= fecha_inicio`).
   - `cantidad`: Unidades arrendadas (`> 0`).
   - `estado`: Estado del arriendo (`ACTIVO` o `DEVUELTO`).
   - *Relación:* Vincula a un cliente con un equipo específico.

---

## ⚙️ Reglas de Negocio y Validaciones Clave

- **Control de Stock Transaccional:**
  - Al registrar un arriendo, la cantidad solicitada no puede superar el `stock_disponible`. El descuento se realiza en la misma transacción atómica.
  - Al registrar una devolución, solo se admiten arriendos con estado `ACTIVO`. Pasa a `DEVUELTO` y se restituyen exactamente las unidades al stock disponible. Se impiden devoluciones duplicadas.
- **Integridad Referencial:**
  - No se permite eliminar categorías, equipos o clientes con arriendos o dependencias activas sin control explícito previo.
- **Fechas:**
  - La fecha de fin prevista no puede ser anterior a la fecha de inicio.
- **Persistencia:**
  - Los datos permanecen almacenados en la base SQLite local entre sesiones.

---

## 📊 Gráficos Estadísticos (Matplotlib)

La aplicación integra reportes visuales embebidos o generados con datos reales:
1. **Arriendos por Categoría:** Cantidad de operaciones de arriendo distribuidas por cada categoría.
2. **Equipos más Solicitados:** Ranking de equipos con mayor número de transacciones de arriendo.

---

## 🏭 Patrón de Diseño: Factory Method

Se implementa el patrón creacional **Factory Method** para desacoplar la instanciación de equipamiento deportivo según su tipo o clasificación (por ejemplo: implementos acuáticos, de montaña, de cancha/balón, etc.), encapsulando reglas de validación o inicialización particulares antes de su persistencia en el modelo relacional.

---

## 🚀 Instalación y Puesta en Marcha

### Prerrequisitos
- Python 3.10 o superior instalado.

### 1. Clonar o descargar el repositorio
```bash
git clone <URL_DEL_REPOSITORIO>
cd "PROGRAMACIÓN II"
```

### 2. Crear y activar un entorno virtual (recomendado)
En Windows (PowerShell):
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Ejecutar la aplicación
```bash
python main.py
```
*(La base de datos SQLite se inicializa automáticamente al arrancar si no existe).*

---

## 🧪 Pruebas de Demostración (Checklist de Validación)

| Paso | Acción | Resultado Esperado |
| :---: | :--- | :--- |
| **1** | Crear categoría y equipo con stock total = 5 | Stock disponible = 5 |
| **2** | Crear cliente y registrar arriendo de 2 unidades | Stock disponible = 3; Arriendo en estado `ACTIVO` |
| **3** | Intentar arrendar 4 unidades adicionales del mismo equipo | Operación rechazada (stock insuficiente); stock sigue en 3 |
| **4** | Devolver arriendo de 2 unidades | Stock disponible = 5; Arriendo cambia a `DEVUELTO` |
| **5** | Intentar devolver nuevamente el mismo arriendo | Operación rechazada; stock permanece en 5 |
| **6** | Cerrar y reabrir aplicación; generar gráficos | Datos persisten íntegros en SQLite y gráficos reflejan datos |

---

## 📚 Fuentes y Referencias Consultadas

- **Tkinter & ttk:** Documentación oficial de Python (`tkinter` / `tkinter.ttk`).
- **SQLAlchemy:** Guía oficial de SQLAlchemy ORM (Declarative Mapping & Session transactions).
- **Matplotlib:** Documentación oficial de Matplotlib (Backend TkAgg para embeber gráficos en Tkinter).
- **Factory Method:** Refactoring Guru (*Design Patterns - Factory Method*).

---

## 👥 Integrante

- Benjamin Pedraza V.
