"""
Modulo de Gestion Energetica y Mapeo Modbus I2C.
Controlador Solar Fotovoltaico Phocos MPPT.
Integrado en Tarea 5 - Grupo 24 (UNAD).
Cumple con estandar PEP 8 (longitud de linea <= 79 caracteres).
"""

MAPA_REGISTROS_MPPT = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
        "descripcion": "Voltaje del Arreglo Fotovoltaico (Voc)"
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
        "descripcion": "Corriente de Carga del Banco de Baterias"
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
        "descripcion": "Estado del Relevador de Salida de Carga"
    }
}


def consultar_registro_seguro(direccion_hex):
    """
    Consulta un registro de hardware en el mapa sin generar excepciones.
    
    :param direccion_hex: Direccion en formato texto (ej: '0x10').
    :return: Tupla (encontrado: bool, datos: dict o None).
    """
    registro = MAPA_REGISTROS_MPPT.get(str(direccion_hex).strip().lower())
    if registro is not None:
        return True, registro
    return False, None
