import sys
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import DATABASE_URL
from models.producto import Producto
from db_config import Base

# Add the project root to the sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

def check_products():
    """Connects to the database and lists all products."""
    engine = create_engine(DATABASE_URL)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    # Bind the engine to the metadata of the Base class
    Base.metadata.bind = engine
    
    db = SessionLocal()
    try:
        print("Conectando a la base de datos...")
        products = db.query(Producto).all()
        
        if not products:
            print("No se encontraron productos en la base de datos.")
        else:
            print(f"Se encontraron {len(products)} productos:")
            for p in products:
                print(f"- ID: {p.id}, Nombre: {p.nombre}, Stock: {p.stock}")
                
    except Exception as e:
        print(f"Ocurrió un error al conectar o consultar la base de datos: {e}")
    finally:
        db.close()
        print("Conexión cerrada.")

if __name__ == "__main__":
    check_products()
