# 202037696_Grupo24 - Sistema Integrado de Monitoreo y Control Industrial

Repositorio central del **Grupo 24** para el curso **Lenguajes Interpretados (Código: 202037696)** - UNAD.

## Descripción del Proyecto
Consolidación modular del sistema de automatización y adquisición de datos en plantas industriales, integrando:
1. **Módulo de Termometría de Precisión (`termo_max31855.py`)**: Interfaz con termocupla SPI MAX31855 para detección de fallas térmicas y compensación de unión fría (Tarea 2).
2. **Módulo de Gestión Energética Fotovoltaica (`mppt_phocos.py`)**: Mapeo y consulta segura a registros Modbus/I2C de controlador solar Phocos MPPT con diccionarios anidados (Tarea 3).
3. **Módulo de Control Hidráulico Optimizado (`histeresis_control.py`)**: Algoritmo de filtrado de histéresis en tiempo real optimizado en CPU (reducción de 102 µs a 3.55 µs, Tarea 4).
4. **Módulo Central de Integración (`main.py`)**: Orquestador principal que ejecuta el diagnóstico global y la telemetría del sistema bajo estricto cumplimiento del estándar **PEP 8**.

## Integrantes y Roles Técnicos (Grupo 24)
- **Líder de Integración:** Juan David Goez Callejas (C.C. 1037545679)
- **Auditor PEP 8:** Rol de Contingencia / Grupo 24
- **Redactor Técnico:** Rol de Contingencia / Grupo 24
- **Revisor de Calidad:** Rol de Contingencia / Grupo 24

## Estructura del Repositorio
```text
202037696_Grupo24/
│── README.md
│── main.py
│── termo_max31855.py
│── mppt_phocos.py
│── histeresis_control.py
└── requirements.txt
```

## Ejecución del Sistema
Para correr el sistema integrado de telemetría:
```bash
python main.py
```
