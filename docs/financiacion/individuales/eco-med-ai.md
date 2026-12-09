# ECO-MED AI · Telemedicina rural y RA — expediente individual v0.1
Fecha 2026-12-09. Alcance público: Prueba de sincronización de modelos; protocolo versionado; estación IA; simulación de anotaciones AR; piloto controlado y validación independiente.
Escenario piloto propuesto, no aprobado ni cotizado. Dos GPU para separar desarrollo y validación; comprobar VRAM y compatibilidad antes de comprar. Dos gateways para redundancia; switch único es riesgo residual. No incluye datos clínicos reales ni aliados.

| EDT | Actividad/entregable | Especificación | Justificación | Unidad | Cantidad | PU USD | Total base USD | Proveedor | URL | Fecha | Impuestos | Flete | Instalación | Tipo | Responsable | Mes | Elegibilidad |
|---|---|---|---|---|---|---:|---:|---|---|---|---|---|---|---|---|---|---|
| 1.1 | Adquisición / estación IA y red | GPU 32 GB ECC RTX PRO 4500 | Inferencia y pruebas independientes | equipo | 2 | 4799.99 | 9599.98 | B&H | https://www.bhphotovideo.com/c/product/1938760-REG/nvidia_900_5g147_2250_000_01_rtx_pro_4500_blackwell.html | 2026-12-09 | pendiente | pendiente | pendiente | CAPEX | TI | 2 | por convocatoria |
| 1.2 | Adquisición / estación IA y red | Gateway UDM-Pro | Red clínica simulada con respaldo | equipo | 2 | 379 | 758.00 | Ubiquiti | https://store.ui.com/us/en/products/udm-pro | 2026-12-09 | pendiente | pendiente | pendiente | CAPEX | TI | 2 | por convocatoria |
| 1.3 | Adquisición / estación IA y red | Switch 10GbE Pro XG 24 | Transferencia de modelos y almacenamiento | equipo | 1 | 1099 | 1099.00 | Ubiquiti | https://store.ui.com/us/en/category/all-switching | 2026-12-09 | pendiente | pendiente | pendiente | CAPEX | TI | 2 | por convocatoria |

Subtotal parcial base: USD 11456.98. Precios publicados EEUU, no cotizaciones. Recargos publicados gateway 417 y switch 1211 USD, no incluidos en base; confirmar aplicabilidad.

## EDT pendiente de valoración
| EDT | Entregable | Unidad/cantidad preliminar | Mes | Responsable | Tipo |
|---|---|---|---|---|---|
| 1.4 | Servidores completos sin duplicar GPU: CPU ECC RAM chasis PSU NIC | 2 nodos | 2 | TI | CAPEX |
| 1.5 | NAS cifrado, copia offline y restauración | 1 sistema | 2 | TI | CAPEX |
| 1.6 | Sede independiente, UPS, refrigeración, control acceso | 1 sede | 1–3 | Infraestructura | CAPEX/OPEX |
| 2.1 | Móviles AR y sensores de simulación | 6 kits piloto | 3 | Ingeniería | CAPEX |
| 2.2 | Pasarelas y enlaces de prueba | 2 kits | 3 | Comunicaciones | CAPEX |
| 2.3 | Simuladores y banco anatómico | 1 banco | 4 | Clínico | CAPEX |
| 3.1 | Desarrollo y validación | 2 ingenieros × 36 meses | 1–36 | Dirección | OPEX |
| 3.2 | Revisión clínica y ética | 1 profesional × 36 meses | 1–36 | Clínico | OPEX |
| 3.3 | Dirección y administración | 1 responsable × 36 meses | 1–36 | Dirección | OPEX |
| 4.1 | Energía, conectividad, mantenimiento, seguridad | 36 meses | 1–36 | TI | OPEX |
| 4.2 | Evaluación independiente y permisos | 1 paquete | 24–36 | Calidad | OPEX |

Todas las partidas pendientes carecen de precio, proveedor, URL, impuestos, flete e instalación confirmados; elegibilidad pendiente. Prestaciones por calcular según contratación colombiana. Cronograma: M1–3 diseño/adquisición, M4–12 prototipo, M13–24 pruebas, M25–36 validación. Flujo parcial: M2 11456.98 USD, otros meses sin valoración (no cero). Curva S total no calculable. Riesgos: importación, incompatibilidad GPU, conectividad, privacidad, aprobación ética; reservas pendientes de probabilidad e impacto. No certificar como completo. No sumar referencias históricas a estas partidas.
