"""
Modulo de Termometria de Precision Industrial.
Sensor MAX31855 con bus SPI para lectura de termocupla tipo K.
Integrado en Tarea 5 - Grupo 24 (UNAD).
Cumple con estandar PEP 8 (longitud de linea <= 79 caracteres).
"""


def procesar_lectura_termocupla(t_termocupla, t_referencia, flag_falla):
    """
    Evalua el estado del sensor termico y valida fallas de conexion.
    
    :param t_termocupla: Temperatura medida por la sonda en Celsius.
    :param t_referencia: Temperatura de la union fria interna.
    :param flag_falla: Booleano que indica circuito abierto o corto.
    :return: Diccionario con diagnostico termico normalizado.
    """
    if flag_falla:
        return {
            "estado": "FALLA_HARDWARE",
            "mensaje": "Alerta: Circuito abierto o corto detectado en sensor.",
            "temperatura_segura": False
        }

    diferencial = t_termocupla - t_referencia
    estado_operativo = "NORMAL" if t_termocupla <= 450.0 else "SOBRETEMPERATURA"

    return {
        "estado": estado_operativo,
        "temp_proceso_c": round(t_termocupla, 2),
        "temp_interna_c": round(t_referencia, 2),
        "diferencial_termico": round(diferencial, 2),
        "temperatura_segura": t_termocupla <= 450.0
    }
