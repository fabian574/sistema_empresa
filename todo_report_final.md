# Informe Detallado del Proyecto

## Resumen General
El proyecto es un sistema de gestión integral desarrollado con un backend en Python (FastAPI) y un frontend en React (Vite). También incluye una interfaz gráfica de usuario (GUI) de escritorio construida con Tkinter. El sistema abarca funcionalidades de ventas, compras, inventario, contabilidad, gestión de usuarios y proveedores, con capacidades de importación/exportación de datos vía Excel.

## Tecnologías Utilizadas

### Backend
*   **Framework:** FastAPI
*   **Base de Datos:** PostgreSQL (implícito por `psycopg2-binary` y `sqlalchemy`)
*   **ORM/Migraciones:** SQLAlchemy, Alembic
*   **Autenticación:** Servicio propio (`login_service.py`)
*   **Manejo de Datos:** Pandas, openpyxl
*   **Servicios:** Módulos personalizados para cada funcionalidad (ej. `producto_service.py`, `venta_service.py`, `contabilidad_service.py`)
*   **Dependencias Clave:** `requirements.txt` (lista completa adjunta)

### Frontend
*   **Framework:** React
*   **Bundler/Build Tool:** Vite
*   **Estilos:** Tailwind CSS, Material UI, Emotion
*   **Routing:** React Router DOM
*   **HTTP Client:** Axios
*   **Componentes UI:** Radix UI, Lucide React
*   **Dependencias Clave:** `frontend/package.json` (lista completa adjunta)

### GUI de Escritorio
*   **Framework:** Tkinter
*   **Lógica de Login:** Implementada en `gui/login_gui.py`, interactúa con `services.login_service` para autenticación.
*   **Menú Principal:** La estructura del menú principal se encuentra en `gui/menu_principal_gui.py`, integrando la mayoría de las funcionalidades de la aplicación y gestionando la visibilidad de opciones según el rol del usuario.

## Estructura del Proyecto

### Directorios Principales
*   `backend/`: Código fuente del backend.
*   `frontend/`: Código fuente del frontend (React).
*   `models/`: Definiciones de modelos de datos (SQLAlchemy).
*   `services/`: Lógica de negocio y servicios de la aplicación.
*   `gui/`: Código fuente de la interfaz gráfica de usuario (Tkinter).
*   `migrations/`: Scripts de migración de base de datos (Alembic).
*   `scripts/`: Scripts de utilidad (ej. creación de usuario admin).
*   `static/`: Archivos estáticos para el frontend (CSS, JS, imágenes).
*   `tests/`: Pruebas unitarias y de integración.
*   `utils/`: Utilidades generales.

## Funcionalidades Principales

### Autenticación y Gestión de Usuarios
*   Login de usuarios a través de API (`/login` en FastAPI).
*   Gestión de usuarios (creación, visualización, etc.) en el frontend y backend.
*   La GUI de escritorio inicia con una pantalla de login que valida credenciales contra el backend.
*   **Implementación Frontend:** La página `CrearUsuario` permite registrar nuevos usuarios a través de un formulario que interactúa con el backend.

### Gestión de Productos e Inventario
*   CRUD completo para productos (crear, leer, actualizar, eliminar/inactivar).
*   Visualización de inventario, toma de inventario físico, resultados de inventario, kardex.
*   Registro de mermas.
*   Importación y exportación de productos vía archivos Excel.
*   La lógica de producto se maneja en `services/producto_service.py`, incluyendo operaciones de base de datos y validaciones.
*   **Implementación en Frontend:** La página de inventario (`frontend/src/pages/Dashboard/Inventario.jsx`) ahora incluye la funcionalidad para mostrar, agregar, editar e inactivar productos, interactuando con el backend.

### Detalles de Implementación

#### Gestión de Productos (`services/producto_service.py` y `frontend/src/pages/Dashboard/Inventario.jsx`)
*   **Backend (`services/producto_service.py`):**
    *   La clase `ProductoService` gestiona la lógica de negocio para los productos.
    *   Métodos CRUD: `crear`, `listar`, `actualizar`, `inactivar` (eliminación lógica).
    *   Funcionalidades de búsqueda: `buscar_por_codigo`, `buscar_por_id`.
    *   Gestión de stock: `ajustar_stock` permite sumar o restar cantidades, con validación de stock mínimo.
    *   Categorías: `obtener_categorias` para listar categorías únicas.
    *   Integración con proveedores: `listar_por_proveedor` para asociar productos a proveedores.
    *   Utiliza `db_config.py` para la conexión a la base de datos y `models.producto.Producto` para la definición del modelo.
*   **Frontend (`frontend/src/pages/Dashboard/Inventario.jsx`):**
    *   Componente React que utiliza `@tanstack/react-query` para la gestión de estado de datos y `axios` para interactuar con la API de productos (`/api/v1/productos/`).
    *   **Visualización:** Muestra los productos en una `DataTable` con columnas para código, nombre, categoría, stock (con indicadores visuales para stock bajo/sin stock), stock mínimo, precio y fecha de vencimiento (con indicadores para productos próximos a vencer/vencidos).
    *   **Filtros y Búsqueda:** Permite buscar productos por texto, filtrar por categoría y por estado de stock (bajo, sin stock, por vencer, vencido).
    *   **Acciones:**
        *   **Agregar Producto:** Un `Dialog` con `ProductForm` para crear nuevos productos.
        *   **Editar Producto:** Un `Dialog` con `ProductForm` pre-cargado para editar productos existentes.
        *   **Eliminar Producto:** Botón para inactivar lógicamente un producto.
        *   **Ajustar Stock:** Un `Dialog` con `StockAdjustmentForm` para modificar el stock de un producto.
    *   **Estadísticas:** Muestra tarjetas con el total de productos, valor del inventario, alertas de stock y productos próximos a vencer/vencidos.
    *   **Paginación y Ordenamiento:** La tabla de datos soporta paginación y ordenamiento.

#### Gestión de Usuarios (`frontend/src/pages/Dashboard/CrearUsuario.jsx`)
*   **Frontend (`frontend/src/pages/Dashboard/CrearUsuario.jsx`):**
    *   Componente React que proporciona un formulario para la creación de nuevos usuarios.
    *   **Campos:** Incluye campos para `username`, `password` y `rol` (con opciones como "Administrador", "Vendedor", "Bodeguero").
    *   **Validación:** Realiza una validación básica en el cliente para campos obligatorios.
    *   **Comunicación con Backend:** Envía los datos del nuevo usuario a la API (`/api/users`) utilizando `axios.post`.
    *   **Feedback al Usuario:** Muestra mensajes de éxito o error (`Alert` de Material UI) después de la operación.
    *   **UI/UX:** Utiliza componentes de Material UI para una interfaz de usuario consistente y amigable.

### Ventas y Punto de Venta (POS)
*   Funcionalidad de punto de venta.
*   Registro de ventas, tickets, pagos.
*   Reportes de ventas.
### Compras y Proveedores
*   Gestión de órdenes de compra.
*   Recepción de mercadería.
*   Control de proveedores.

### Contabilidad
*   Plan de cuentas.
*   Libro diario.
*   Reportes financieros.
*   Cierre de caja.
