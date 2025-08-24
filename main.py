# main.py

import os
import importlib
from db_config import init_db, get_db
from models.usuario import Usuario
from werkzeug.security import generate_password_hash

# Cargar dinámicamente todos los modelos para asegurar que Base.metadata los reconozca
models_dir = os.path.join(os.path.dirname(__file__), 'models')
for filename in os.listdir(models_dir):
    if filename.endswith('.py') and filename != '__init__.py':
        module_name = filename[:-3]  # Eliminar '.py'
        importlib.import_module(f'models.{module_name}')

def crear_usuario_admin():
    with get_db() as db:
        if not db.query(Usuario).filter_by(username="admin").first():
            admin = Usuario(
                username="admin",
                password_hash=generate_password_hash("admin123"),
                rol="admin"  # ← se corrige aquí
            )
            db.add(admin)
            try:
                db.commit()
                print("✅ Usuario admin creado: admin / admin123")
            except Exception as e:
                print("❌ Error al crear el usuario admin:", e)
                db.rollback()
        else:
            print("ℹ️ El usuario admin ya existe.")

if __name__ == "__main__":
    init_db()
    crear_usuario_admin()
    print("Base de datos inicializada correctamente.")
