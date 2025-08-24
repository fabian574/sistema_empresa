# test_launch_crear_usuario.py
from services.usuario_service import buscar_usuario_por_username
from gui.crear_usuario_gui import lanzar_gui_crear_usuario
# Buscar un usuario admin existente para pasarlo como usuario_actual
usuario_admin = buscar_usuario_por_username("admin")
if not usuario_admin:
    # Si no existe admin, crear uno rápidamente (esto asume que get_db funciona)
    from services.usuario_service import crear_usuario
    try:
        crear_usuario("admin", "admin123", "admin")
        usuario_admin = buscar_usuario_por_username("admin")
    except Exception as e:
        print("No se pudo crear admin automáticamente:", e)

# Lanzar GUI
lanzar_gui_crear_usuario(usuario_admin)