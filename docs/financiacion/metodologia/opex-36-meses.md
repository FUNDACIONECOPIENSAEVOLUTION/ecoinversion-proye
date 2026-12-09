# ECOFUND — OPEX 36 meses
Fecha: 2026-12-09. Metodología preliminar, sin cotizaciones definitivas.

| Código | Partida | Unidad | Base de cálculo |
|---|---|---|---|
| OPE-001 | Electricidad | kWh | Consumo medido o potencia × horas × factor de carga × tarifa |
| OPE-002 | Agua | m³ | Consumo × tarifa |
| OPE-003 | Internet | mes | Plan contratado × meses activos |
| OPE-004 | Nube y API IA | unidad de consumo | Tokens, GPU-horas, almacenamiento y tráfico × tarifa |
| OPE-005 | Licencias | usuario-mes | Usuarios activos × tarifa |
| OPE-006 | Mantenimiento preventivo | intervención | Frecuencia × cotización |
| OPE-007 | Repuestos | unidad | Inventario crítico × costo |
| OPE-008 | Consumibles | unidad | Producción prevista × consumo unitario |
| OPE-009 | Combustible | litro | Horas de operación × consumo × tarifa |
| OPE-010 | Logística | viaje | Viajes × costo |
| OPE-011 | Calibración | instrumento | Frecuencia × cotización |
| OPE-012 | Gestión de residuos | kg | Generación × tarifa autorizada |
| OPE-013 | Limpieza y seguridad | mes | Contrato × meses activos |
| OPE-014 | Auditoría | servicio | Alcance × cotización |
| OPE-015 | Capacitación | persona-curso | Participantes × tarifa |
| OPE-016 | Arrendamiento | m²-mes | Área habilitada × canon comercial × meses |

## Reglas
- Presupuesto mensual M01–M36 por proyecto, con fechas de inicio y fin de cada partida; separar CAPEX y OPEX.
- Mantener nómina y cargas laborales en su capítulo propio; no duplicar arrendamientos, garantías, mantenimiento incluido, seguros ni servicios compartidos.
- Conservar moneda original, fecha, fuente, tasa de conversión y estado de verificación. USD como moneda de presentación.
- Escenarios de inflación y tipo de cambio explícitos, no cotizaciones. Fórmula anual: costo base × (1+escalamiento)^(año-1).
- Dimensionar consumo eléctrico de GPU, refrigeración, maquinaria y equipos según carga y horas; no asumir operación permanente sin justificación.
- Separar ingresos previstos de financiación y gastos; no asumir ventas garantizadas ni financiar deudas personales históricas.
- No publicar datos privados. Cada partida requiere responsable, EDT, entregable, elegibilidad y evidencia.
- Reservas por riesgo separadas, sujetas a elegibilidad; no duplicar contingencias.
