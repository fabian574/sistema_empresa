# config.py
import os
from dotenv import load_dotenv

# config.py
import os
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

# --- Configuración de la Base de Datos ---
# Lee la URL de la base de datos desde las variables de entorno.
# Si no se encuentra, utiliza una base de datos SQLite local como respaldo.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///sistema_ventas.db")

# Cuentas contables predeterminadas para la automatización de asientos.
# Es crucial que los códigos aquí existan en tu Plan de Cuentas.
CUENTAS_PREDETERMINADAS = {
    # Ventas
    "caja": "1101.01",
    "ventas": "4101.01",
    "iva_debito_fiscal": "2104.01", # IVA de Ventas
    "costo_de_venta": "5101.01",
    "inventario": "1105.01",

    # Compras
    "iva_credito_fiscal": "1107.01", # IVA de Compras
    "cuentas_por_pagar_proveedores": "2101.01"
}

# Puedes agregar aquí otras configuraciones globales más adelante
