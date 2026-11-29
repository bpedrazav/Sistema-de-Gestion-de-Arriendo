# Sistema de Gestión de Arriendo de Equipamiento Deportivo

Proyecto Final – Evaluación 3  
**Asignatura:** Programación II  
**Institución:** Universidad Católica de Temuco  
**Fecha de Entrega:** 1 de Diciembre de 2026  

---

## 📋 Descripción del Proyecto

Aplicación de escritorio desarrollada en Python para la administración de arriendos de implementos deportivos. Permite gestionar categorías, inventario de equipos y clientes, controlar arriendos y devoluciones con validación de stock transaccional, y visualizar reportes estadísticos gráficos. La persistencia de datos se maneja mediante SQLite y el ORM SQLAlchemy.

---

## 🛠️ Tecnologías y Librerías

- **Lenguaje:** Python 3.x
- **Persistencia & ORM:** SQLAlchemy, SQLite
- **Interfaz Gráfica (GUI):** Tkinter / ttk
- **Visualización & Gráficos:** Matplotlib
- **Patrón de Diseño:** Factory Method (creación de equipamiento deportivo por tipo)

---

## 📁 Estructura del Proyecto

El código está organizado de forma clara y directa mediante módulos específicos:

```text
.
├── conexion.py        # Configuración de base de datos SQLite y sesiones con SQLAlchemy
├── modelos.py         # Tablas ORM: Categoria, Equipos, Clientes, Arriendo
├── excepciones.py     # Excepciones personalizadas para reglas de negocio y errores
├── fabricas.py        # Patrón Factory Method para crear equipos según su disciplina
├── servicios.py       # Capa de servicios: control transaccional de stock y validaciones
├── reportes.py        # Generación de gráficos estadísticos con Matplotlib
├── interfaz.py        # Ventana principal y vistas del sistema con Tkinter
├── main.py            # Punto de entrada principal que inicializa y corre la app
├── requirements.txt   # Librerías necesarias (SQLAlchemy, Matplotlib)
└── README.md          # Documentación del proyecto
```

---

## 🧱 Modelo de Datos

El sistema implementa las siguientes entidades principales mediante SQLAlchemy ORM:

1. **`Categoria`**
   - `id`: Clave primaria autoincremental.
   - `nombre`: Cadena de texto (único, obligatorio).
   - `descripcion`: Texto descriptivo.
   - *Relación:* Una categoría tiene muchos equipos.

2. **`Equipos`**
   - `id`: Clave primaria autoincremental.
   - `nombre`: Nombre del implemento deportivo.
   - `categoria_id`: Clave foránea referenciando a `Categoria`.
   - `precio_diario`: Valor numérico (`> 0`).
   - `stock_total`: Cantidad total en inventario (`>= 0`).
   - `stock_disponible`: Unidades disponibles para arriendo (`>= 0`, `<= stock_total`).
   - *Relación:* Pertenece a una categoría y se vincula a múltiples arriendos.

3. **`Clientes`**
   - `id`: Clave primaria autoincremental.
   - `nombre`: Nombre completo del cliente.
   - `correo`: Correo electrónico (único, obligatorio).
   - `telefono`: Teléfono de contacto.
   - *Relación:* Un cliente puede registrar múltiples arriendos.

4. **`Arriendo`**
   - `id`: Clave primaria autoincremental.
   - `equipo_id`: Clave foránea referenciando a `Equipos`.
   - `cliente_id`: Clave foránea referenciando a `Clientes`.
   - `fecha_inicio`: Fecha de inicio del arriendo.
   - `fecha_fin_prevista`: Fecha estimada de entrega (`>= fecha_inicio`).
   - `cantidad`: Unidades arrendadas (`> 0`).
   - `estado`: Estado del arriendo (`ACTIVO` o `DEVUELTO`).

---

## ⚙️ Reglas de Negocio y Validaciones Clave

- **Control de Stock Transaccional:**
  - Al registrar un arriendo, la cantidad solicitada no puede superar el `stock_disponible`. El descuento se realiza en la misma transacción atómica.
  - Al registrar una devolución, solo se admiten arriendos con estado `ACTIVO`. Pasa a `DEVUELTO` y se restituyen exactamente las unidades prestadas. Se impiden devoluciones duplicadas.
- **Fechas:**
  - La fecha de entrega prevista no puede ser anterior a la fecha de inicio.
- **Persistencia:**
  - Los datos permanecen almacenados en la base SQLite local entre sesiones.

---

## 📊 Gráficos Estadísticos (Matplotlib)

La aplicación genera dos reportes gráficos con datos reales:
1. **Arriendos por Categoría:** Cantidad de operaciones de arriendo agrupadas por cada categoría.
2. **Equipos más Solicitados:** Ranking de equipos con mayor cantidad de transacciones de arriendo.

---

## 🏭 Patrón de Diseño: Factory Method

Se implementa el patrón creacional **Factory Method** en `fabricas.py` para desacoplar la creación de equipamiento deportivo según su tipo (acuático, montaña, cancha), aplicando reglas de validación específicas antes de instanciar y persistir el objeto en la base de datos.

---

## 🚀 Instalación y Puesta en Marcha

### Prerrequisitos
- Python 3.10 o superior instalado.

### 1. Clonar o descargar el repositorio
```bash
git clone <URL_DEL_REPOSITORIO>
cd "PROGRAMACIÓN II"
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3. Ejecutar la aplicación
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
| **6** | Cerrar y reabrir aplicación; generar gráficos | Datos persisten íntegros en SQLite y gráficos reflejan datos reales |

---

## 📚 Fuentes Consultadas

- **Tkinter:** Documentación oficial de Python (`tkinter`, `ttk`, `Treeview`, `Notebook`, `messagebox`) — https://docs.python.org/3/library/tkinter.html
- **Matplotlib:** Documentación oficial (`pyplot`, gráficos de barras) — https://matplotlib.org/stable/tutorials/index.html
- **Factory Method:** Refactoring.Guru (Patrón Factory Method en Python) — https://refactoring.guru/es/design-patterns/factory-method/python/example
- **SQLAlchemy ORM:** Documentación oficial de SQLAlchemy 2.0 — https://docs.sqlalchemy.org/en/20/orm/

---

## 👥 Integrante

- Benjamin Pedraza V.
