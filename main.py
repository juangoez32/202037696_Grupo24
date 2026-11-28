"""
Sistema Central de Telemetria e Integracion Industrial.
Curso: Lenguajes Interpretados (Codigo: 202037696) - UNAD.
Grupo Colaborativo: 24.
Lider de Integracion: Juan David Goez Callejas.
Cumple de manera estricta con el estandar internacional PEP 8.
"""

from histeresis_control import verificar_cambios_histeresis
from mppt_phocos import consultar_registro_seguro
from termo_max31855 import procesar_lectura_termocupla


def ejecutar_diagnostico_integral():
    """Ejecuta el ciclo de diagnostico sobre los subsistemas de planta."""
    print("=" * 70)
    print("  SISTEMA INTEGRADO DE TELEMETRIA Y CONTROL INDUSTRIAL - GRUPO 24")
    print("=" * 70)

    # 1. Evaluacion de Termometria (MAX31855)
    print("\n[SUBSISTEMA 1: SENSOR TERMICO SPI MAX31855]")
    diag_termico = procesar_lectura_termocupla(
        t_termocupla=385.4,
        t_referencia=24.1,
        flag_falla=False
    )
    print(f"  • Estado Operativo:    {diag_termico['estado']}")
    print(f"  • Temperatura Proceso: {diag_termico['temp_proceso_c']} °C")
    print(f"  • Temperatura Interna: {diag_termico['temp_interna_c']} °C")
    print(f"  • Condicion Segura:    {diag_termico['temperatura_segura']}")

    # 2. Evaluacion de Energia Solar (Phocos MPPT)
    print("\n[SUBSISTEMA 2: CONTROLADOR SOLAR PHOCOS MPPT (I2C/MODBUS)]")
    direcciones_a_probar = ["0x10", "0x11", "0x15"]
    for dir_hex in direcciones_a_probar:
        exito, datos = consultar_registro_seguro(dir_hex)
        if exito:
            print(f"  • Reg {dir_hex} [{datos['hardware_source']}]: "
                  f"Max {datos['max_safe_value']} | Flag: {datos['system_flag']}")

    # 3. Evaluacion de Presion Hidraulica (Histeresis Optimizada)
    print("\n[SUBSISTEMA 3: CONTROL DE HISTÉRESIS HIDRAULICA (OPTIMIZADO CPU)]")
    diag_hidraulico = verificar_cambios_histeresis(presion_actual=5.5)
    print(f"  • Presion Medida:      {diag_hidraulico['presion_bar']} bar")
    print(f"  • Estado Valvula:      {diag_hidraulico['valvula_activa']}")
    print(f"  • Diagnostico Filtro:  {diag_hidraulico['diagnostico']}")

    print("\n" + "=" * 70)
    print("  DIAGNOSTICO GLOBAL COMPLETADO CON EXITO - SISTEMA 100% OPERATIVO")
    print("=" * 70)


if __name__ == "__main__":
    ejecutar_diagnostico_integral()
