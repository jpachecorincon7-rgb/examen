import json
import os
ARCH_INVENTARIO = "inventario.json"
def buscar_herramienta(id_herramienta):
    if not os.path.exists(ARCH_INVENTARIO):
        return None
    with open(ARCH_INVENTARIO, "r", encoding="uft-8") as f:
        inventario = json.load(f)
    return inventario.get(id_herramienta)
def cambiar_estado_inventario(id_herramienta, nuevo_estado):
    if not os.path.exist(ARCH_INVENTARIO):
        return False
    with open(ARCH_INVENTARIO, "r", encoding="uft-8") as f:
        inventario = json.load(f)
    if id_herramienta in inventario:
        inventario[id_herramienta]["estado"] = nuevo_estado
        with open(ARCH_INVENTARIO, "w", encoding="uft-8") as f:
            json.dump(inventario, f, indent=4, ensure_ascii=False)
        return True
    return False 