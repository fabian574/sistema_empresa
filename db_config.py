from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from contextlib import contextmanager
from config import DATABASE_URL

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from contextlib import contextmanager
from config import DATABASE_URL

# Variables globales para el motor y la sesión
engine = None
SessionLocal = None
Base = declarative_base()

def setup_database(db_url=DATABASE_URL):
    """Inicializa el motor y la sesión de la base de datos."""
    global engine, SessionLocal
    engine = create_engine(
        db_url,
        echo=False,
        pool_pre_ping=True,                # evita conexiones muertas
        connect_args={"client_encoding": "UTF8"}  # 🔹 fuerza UTF-8
    )
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    # Asegurarse de que la Base conozca el motor para la creación de tablas
    Base.metadata.bind = engine
    return engine

# Inicializar con la configuración por defecto al cargar el módulo
setup_database()

@contextmanager
def get_db():
    """Provee una sesión de base de datos para usar con 'with' o dependencias en FastAPI."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """Crea las tablas en la base de datos."""
    Base.metadata.create_all(bind=engine)
    print("Base de datos inicializada correctamente.")
