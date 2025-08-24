import pandas as pd

def check_columns(filepath):
    """Reads an Excel file and prints its column names."""
    try:
        df = pd.read_excel(filepath)
        print("Los nombres de las columnas en el archivo Excel son:")
        for col in df.columns:
            print(f"- '{col}'")
    except FileNotFoundError:
        print(f"Error: El archivo {filepath} no fue encontrado.")
    except Exception as e:
        print(f"Ocurrió un error al leer el archivo: {e}")

if __name__ == "__main__":
    excel_file = "carga_datos1.xlsx"
    check_columns(excel_file)
