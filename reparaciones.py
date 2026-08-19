import os
import json
from datetime import datetime
from inventario import buscar_herramienta, cambiar_estado_inventario

CARPETA_REPORTS = "reports"
ARCH_REPARACIONES = os.path.join(CARPETA_REPORTS, "reparaciones.json")

def validar_fecha_estimada(fecha_texto):
    try:
        fecha_obj = datetime.strptime(fecha_texto, "%Y-%m-%d").date()
        if fecha_obj < datetime.now().date():
            print("ERROR: La fecha estimada no puede ser del pasado.")
            return None
        return fecha_texto
    except ValueError:
        print("ERROR: El formato de fecha debe ser AAAA-MM-DD.")
        return None

def cargar_reparaciones():
    if not os.path.exists(CARPETA_REPORTS):
        os.makedirs(CARPETA_REPORTS)
    if not os.path.exists(ARCH_REPARACIONES):
        return {}
    with open(ARCH_REPARACIONES, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar_reparaciones(datos):
    with open(ARCH_REPARACIONES, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)

def registrar_reparacion(id_herramienta, fecha_fin_est, observaciones=""):
    herramienta = buscar_herramienta(id_herramienta)
    
    if herramienta is None:
        print("ERROR: La herramienta no existe en el inventario.")
        return

    if herramienta["estado"] == "En reparación":
        print("ADVERTENCIA: Esta herramienta ya esta en reparacion.")
        return

    fecha_validada = validar_fecha_estimada(fecha_fin_est)
    if fecha_validada is None:
        return

    reparaciones = cargar_reparaciones()
    fecha_hoy = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    reparaciones[id_herramienta] = {
        "id_herramienta": id_herramienta,
        "nombre": herramienta["nombre"],
        "fecha_inicio_reparacion": fecha_hoy,
        "fecha_estimada_finalizacion": fecha_validada,
        "observaciones": observaciones,
        "completada": False
    }

    guardar_reparaciones(reparaciones)
    cambiar_estado_inventario(id_herramienta, "En reparación")
    print("REGISTRO EXITOSO: La herramienta cambio a 'En reparación'.")

def listar_reparaciones():
    reparaciones = cargar_reparaciones()
    en_proceso = []
    for h_id, info in reparaciones.items():
        if not info["completada"]:
            en_proceso.append(info)

    if not en_proceso:
        print("\n--- No hay herramientas en reparacion actualmente ---")
        return

    print("\n--- LISTADO DE HERRAMIENTAS EN REPARACION ---")
    for rep in en_proceso:
        print("ID:", rep["id_herramienta"])
        print("Nombre:", rep["nombre"])
        print("Inicio:", rep["fecha_inicio_reparacion"])
        print("Estimado Fin:", rep["fecha_estimada_finalizacion"])
        print("Observaciones:", rep["observaciones"])
        print("-" * 40)

def finalizar_reparacion(id_herramienta):
    reparaciones = cargar_reparaciones()
    
    if id_herramienta not in reparaciones or reparaciones[id_herramienta]["completada"]:
        print("ERROR: No hay reparaciones activas para este ID.")
        return

    reparaciones[id_herramienta]["completada"] = True
    guardar_reparaciones(reparaciones)
    cambiar_estado_inventario(id_herramienta, "Activa")
    print("ACTUALIZACION EXITO: Herramienta vuelve a estar disponible (Activa).")