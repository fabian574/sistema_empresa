# scripts/create_db.py

"""
Este script se ejecuta una sola vez para crear la base de datos y todas las tablas
registradas en el sistema. Utiliza los modelos centralizados en `models/__init__.py`.
"""

from db_config import engine  # engine y Base vienen de database.py
from models import Base      # Base ya importa todos los modelos correctamente

# Crear las tablas en la base de datos
Base.metadata.create_all(engine)

print(" Base de datos y tablas creadas correctamente.")
