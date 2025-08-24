import sys
import os
import pandas as pd
from services.producto_service import ProductoService

# Add the project root to the sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

def import_products_from_excel(filepath):
    """Imports products from an Excel file into the database."""
    try:
        df = pd.read_excel(filepath)
        print(f"Leyendo datos desde {filepath}...")

        required_columns = ["codigo_barras", "nombre", "precio", "costo_producto", "stock"]
        for col in required_columns:
            if col not in df.columns:
                print(f"Error: La columna '{col}' no se encuentra en el archivo Excel.")
                return

        for _, row in df.iterrows():
            try:
                codigo_barras = str(row["codigo_barras"])
                nombre = str(row["nombre"])
                precio = float(row["precio"])
                costo = float(row["costo_producto"])
                stock = int(row["stock"])
                categoria = str(row.get("categoria", ""))

                # Check if product already exists
                existing = ProductoService.buscar_por_codigo(codigo_barras)
                if existing:
                    # Update existing product
                    update_data = {
                        "nombre": nombre,
                        "precio": precio,
                        "costo_producto": costo,
                        "stock": stock,
                        "categoria": categoria,
                    }
                    ProductoService.actualizar(existing.id, update_data)
                    print(f"Producto actualizado: {nombre}")
                else:
                    # Create new product
                    ProductoService.crear(
                        codigo_barras=codigo_barras,
                        nombre=nombre,
                        precio=precio,
                        costo_producto=costo,
                        stock=stock,
                        categoria=categoria,
                    )
                    print(f"Producto creado: {nombre}")

            except Exception as e:
                print(f"Error procesando la fila: {row.to_dict()}. Error: {e}")

        print("\nImportación de datos completada.")

    except FileNotFoundError:
        print(f"Error: El archivo {filepath} no fue encontrado.")
    except Exception as e:
        print(f"Ocurrió un error inesperado durante la importación: {e}")

if __name__ == "__main__":
    excel_file = "carga_datos1.xlsx"
    import_products_from_excel(excel_file)
