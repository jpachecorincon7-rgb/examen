import sys
import os


ruta_raiz = os.path.dirname(os.path.abspath(__file__))
ruta_modulos = os.path.join(ruta_raiz, "modulos_inventario")

if ruta_modulos not in sys.path:
    sys.path.append(ruta_modulos)

from modulos_inventario import registrar_reparacion, listar_reparaciones, finalizar_reparacion

def ejecutar_consola():
    while True:
        print("\n=== CONTROL DE HERRAMIENTAS ===")
        print("1. Ejecutar comando: registrar_reparacion")
        print("2. Mostrar listado de reparaciones")
        print("3. Terminar reparacion (Volver a Activa)")
        print("4. Salir")
        
        opcion = input("Seleccione una opcion: ").strip()
        
        if opcion == "1":
            id_h = input("ID de herramienta (ej: H1): ").strip()
            fecha_est = input("Fecha estimada fin (AAAA-MM-DD): ").strip()
            obs = input("Observaciones: ").strip()
            registrar_reparacion(id_h, fecha_est, obs)
            
        elif opcion == "2":
            listar_reparaciones()
            
        elif opcion == "3":
            id_h = input("ID de herramienta reparada: ").strip()
            finalizar_reparacion(id_h)
            
        elif opcion == "4":
            print("Cerrando programa.")
            sys.exit()
        else:
            print("Opcion no valida.")

if __name__ == "_main_":
    ejecutar_consola()