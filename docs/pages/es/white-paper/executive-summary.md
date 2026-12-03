# Resumen ejecutivo

**Cosmo-Local Credit ya está en funcionamiento** en [cosmolocal.credit](https://cosmolocal.credit). [Grassroots Economics Foundation](https://grassecon.org) (GEF) desarrolla, mantiene y opera CLC App, posee los derechos de autor del software original de CLC y coordina la red de este servicio abierto al público. Los Emisores y los Responsables de los Fondos conservan sus propias responsabilidades; el software de terceros conserva sus respectivos derechos y licencias.

Este documento describe el servicio que ya funciona y distingue las propuestas futuras. Las funciones propuestas son diseños para el futuro. Las capacidades que dependen del despliegue solo se aplican cuando se cumplen las condiciones indicadas.

El **Protocolo de agrupación de compromisos (CPP)** describe cómo Fondos de Compromisos, gobernada de forma independiente, puede gestionar los compromisos canjeables, publicar los métodos y límites de los tipos de cambio, mantener inventarios y permitir un intercambio responsable. Los emisores siguen siendo responsables de sus compromisos de vales. Responsables de Fondos sigue siendo responsable de las normas del grupo y de cualquier garantía que asuman expresamente. Ni el CLC App ni el GEF son un garante universal.

Protocol v1.1.0 proporciona los componentes actuales para el intercambio directo: `GiftableToken`, `SwapPool`, registros y módulos de valoración opcionales, límites de saldo de tokens del Fondo, comisiones del Fondo, una comisión adicional del protocolo y un `SwapRouter` Solidity que solo calcula cotizaciones. La CLC App y CLC Core de producción descubren ahora rutas en la misma cadena a través de hasta tres Fondos, producen cotizaciones en un bloque fijado, simulan y preparan lotes atómicos firmados por la billetera, los retransmiten y agrupan sus registros de liquidación. Los contratos siguen sin registrar el cumplimiento en el mundo real, crear participaciones automáticas para proveedores de liquidez, realizar enrutamiento intercadena o compensación por lotes, ni proporcionar reservas, garantías o seguros universales.

El histórico **Sarafu Network** utilizaron los conceptos de participación de compromisos en las monedas comunitarias, los grupos de ahorro, los sistemas de ayuda mutua y los compromisos de producción. Su servicio pasó más tarde al CLC App. Esta no fue una representación de que todas las cuentas históricas, billetera, token, vale, Fondo, saldo, informe, participante o obligación migraron.

**Instantánea histórica de Sarafu Network — Actividad de Celo desde el 5 de julio de 2023 hasta el 20 de julio de 2025**

**Fuente:** [Tabla de control de análisis de Dune](https://dune.com/grassrootseconomics/sarafu-network)

- 26.367 usuarios
- 285.197 intercambios entre pares
- 188 exclusivo activo Fondos de Compromisos
- 745 vales activos únicos
- $320.692 volumen de intercambios de Fondos
- 899 los informes publicados ([archivo de informes históricos](https://sarafu.network/reports))

Estas cifras son evidencia histórica, no cifras actuales de uso de CLC.

Las cifras reproducen las etiquetas publicadas en el panel para un único período de medición coherente. «Usuario», «activo», «intercambio» y la conversión a USD del volumen de intercambios de Fondos dependen de las consultas y del método de valoración subyacentes del panel; no deben tratarse como definiciones universales de indicadores de CLC. Este repositorio no ha recalculado el conjunto de datos de forma independiente. Cualquier reutilización debe conservar las fechas, el enlace a la fuente, las etiquetas y su carácter histórico. Los requisitos de medición propuestos en el [Apéndice C](/es/white-paper/appendix-c-kpi-definitions) son más estrictos para futuros informes.

El diseño más amplio de CLC combina el enrutamiento actual con propuestas sobre cómo las redes compatibles podrían:

1. ampliar los servicios de enrutamiento responsables a otros perfiles de registro o política y a otros dominios;
2. coordinar servicios de red responsables sin que se imponga la responsabilidad local;
3. apoyar los mandatos de liquidez, garantías, reservas o pólizas de seguros financiados por separado;
4. medir los swaps de grupo por separado de la presentación, cumplimiento y descarga de los vales; y
5. utilizar un porcentaje de red propuesto y comisiones de servicio adoptadas por separado para financiar servicios compartidos.

La propuesta incluye un **token de gobernanza CLC propuesto** y un **Fondo de Red CLC propuesto**. Ninguno de los dos forma parte de la aplicación actual ni de Protocol v1.1.0.

Bajo el modelo propuesto, los participantes en la liquidez y la gobernanza solo podrían actuar a través de programas adoptados por separado con elegibilidad, riesgos, controles, derechos de transferencia, términos de recuperación y reglas de tarifas publicadas. Los depósitos ordinarios de la Reserva no crean derechos automáticos de participación, reembolso, retiro, recompensa o gobierno.

El objetivo común es:

> Aumentar el intercambio responsable y el cumplimiento de los compromisos del mundo real al tiempo que se preserva el cuidado, la equidad, la responsabilidad local y la resiliencia.

La lucha contra la captura y la salida creíble siguen siendo los objetivos centrales del diseño. Los controles propuestos incluyen la gobernanza retrasada en el tiempo, los umbrales de aprobación múltiple, la delegación transparente, las reglas de conflicto, la revisión de incidentes y un proceso documentado de forja y migración. Estos controles reducirían los riesgos de gobernanza seleccionados, pero no eliminarían las pérdidas ni garantizarían los resultados.
