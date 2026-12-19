# Mecanismos de gobernanza

[Grassroots Economics Foundation](https://grassecon.org) (**GEF**) desarrolla, mantiene y opera la **[CLC App en funcionamiento](https://cosmolocal.credit)** y supervisa y coordina la red de este servicio abierto al público. Su función operativa abarca el software compartido, los servicios de apoyo, las normas de la plataforma, la moderación de catálogos y la coordinación.

Esa supervisión se complementa con la responsabilidad local: los Emisores responden por las promesas de sus Vales y los Responsables de los Fondos por sus Fondos y sus reglas publicadas. Las redes compatibles y los Fondos con gobernanza independiente pueden adoptar distintas formas jurídicas, sistemas de votación y organizaciones responsables.

GEF puede aplicar normas mínimas de inclusión o seguridad, moderar contenido, restringir funciones de la aplicación y coordinar las operaciones técnicas. Salvo que acepte expresamente otra función para un acuerdo concreto, GEF no es el Emisor de un Vale creado por un usuario, el Responsable de un Fondo creado por un usuario, ni garante, aseguradora, custodio, prestamista, prestatario, responsable del canje ante el emisor o parte de una transacción entre usuarios.

El [Términos de servicio](/es/governance/terms) regir el uso de la aplicación pública y explicar estas responsabilidades en detalle.

**Derechos de autor del software.** Grassroots Economics Foundation posee los derechos de autor del software original de CLC. El código fuente de CLC App se publica bajo [AGPL-3.0](https://github.com/cosmo-local-credit/clc-app/blob/master/LICENSE). El código y los materiales de terceros conservan sus respectivos derechos y licencias. Los derechos de autor del software, la operación de la plataforma y el control de un Fondo concreto son responsabilidades distintas.

[Conceptos y vocabulario](/es/introduction/concepts) mapas de estos roles públicos a la propiedad de contratos, administración de proxy, control de dependencias, moderación de catálogo y recibo de tarifas.

## Responsabilidad por función

- **Emitentes de vales** gobiernan sus propias Ofertas. Publican información exacta sobre identidad, capacidad, suministro, valoración, vencimiento, presentación, cumplimiento, geografía, tiempo, tarifas, restricción y recursos, y siguen siendo responsables de cumplir esos compromisos.
- **Responsables de Fondos** regir la admisión, la curaduría de activos, la valoración, las tarifas, los límites, el inventario, las reservas, las contribuciones, los conflictos, la procedencia, la configuración, las pausas, las actualizaciones y cualquier mecanismo de garantía o asignación de pérdidas para sus Fondos.
- **Los administradores de registros y servicios** pueden decidir qué Fondos o activos aparecen en un registro y establecer las reglas operativas para el descubrimiento, el enrutamiento, el seguimiento, el apoyo a la liquidez u otros servicios compartidos. Su autoridad sobre esos servicios no se extiende automáticamente al inventario de un Fondo ni a las obligaciones de un emisor.
- **Los usuarios** decidir si un emisor, un vale, una reserva, una cotización y una transacción son aceptables y legales para ellos. Una entrada en el registro o una lista de aplicaciones no es una garantía ni un respaldo.

Una persona o organización puede desempeñar más de una función, pero debe revelar cada función y los conflictos y obligaciones que se derivan de ella.

## Gestión a nivel de los Fondos

Un Responsable del Fondo responde por las reglas publicadas de ese Fondo sobre selección, valoración, límites, comisiones, condiciones de intercambio, compromisos aceptados, política de inventario, disputas locales, procesos de reparación y cambios de gobernanza autorizados. La autoridad técnica puede estar repartida entre el propietario de `SwapPool`, el administrador del proxy, los controladores de dependencias, los firmantes de un multisig y los destinatarios de comisiones; las reglas públicas deben distinguir esos poderes en vez de tratarlos como una sola función.

La reparación dentro de un Fondo corresponde a su gobernanza autorizada y a las partes responsables. Un Responsable puede corregir una configuración, suspender una admisión, abordar una disputa local o adoptar una medida correctiva dentro de su autoridad. No puede borrar el historial público de transacciones ni liberar silenciosamente a un emisor de la obligación independiente asociada a su vale.

## Operaciones a nivel de red

La CLC App y sus servicios de apoyo ayudan a los participantes a descubrir Vales, organizar intercambios y comprobar los resultados. Los operadores son responsables de sus propios servicios y de explicar sus fallos. La [documentación definitiva del software](https://software.cosmolocal.credit/core-api/), en inglés, describe los sistemas de apoyo y su operación.

Un operador puede pausar o corregir su propio servicio, actualizar el estado indexado, excluir caminos no admitidos, explicar un fallo y coordinarse con los Responsables afectados. Esa función operativa no le da autoridad para cambiar las reglas de un Fondo independiente, mover su inventario, anular el compromiso de un emisor ni resolver una disputa local sobre el cumplimiento.

El enrutamiento actual iniciado por los participantes tampoco autoriza el reequilibrio automático de Fondos. Cualquier servicio de reequilibrio, compensación, liquidez compartida, garantía o seguro requeriría una autoridad, controles, partes responsables y condiciones publicadas por separado.

## Gestión a nivel de los registros

Un administrador de registro o catálogo puede abordar fichas incorrectas, la integridad de las identidades y los metadatos, los permisos del registro, el estado de publicación, fallos del servicio y procedimientos de corrección, suspensión o apelación. La inclusión en un registro facilita el descubrimiento; no constituye por sí sola una evaluación de la capacidad del emisor, una garantía del Fondo ni una prueba de cumplimiento.

Corregir o retirar una ficha no revierte una liquidación en la cadena, no elimina un saldo, no cambia la configuración gobernada de forma independiente de un Fondo ni descarga un compromiso pendiente. Esos resultados requieren la autoridad y el proceso aplicables al contrato, inventario, emisor u obligación jurídica correspondiente.

Las reglas regionales de inclusión pueden exigir aprobación para nuevos recursos y cambios. Las solicitudes pendientes o rechazadas no sustituyen automáticamente una publicación existente; la asignación geográfica de un administrador limita su autoridad. Una excepción para cuentas de confianza o una regla de publicación automática es un permiso operativo, no un respaldo ni una garantía. La [referencia de recursos](https://software.cosmolocal.credit/core-api/resources-and-visibility), en inglés, mantiene el funcionamiento actual de las autorizaciones y revisiones.

## Pruebas de ruta y responsabilidad

Un intercambio enrutado conserva los límites entre sus Fondos. Cada Fondo aplica sus propias reglas y controles. Un recibo conjunto no fusiona la gobernanza de los Fondos ni transfiere la responsabilidad de un Emisor al operador de enrutamiento. Para los registros técnicos de las transacciones, consulta la [referencia de intercambios del software](https://software.cosmolocal.credit/contracts/swaps).

El recibo puede demostrar la selección de la ruta, la autorización, el estado de la transacción, los importes liquidados y las comisiones de cada paso. La presentación, el cumplimiento real y la descarga requieren pruebas separadas y siguen siendo responsabilidad del emisor identificado y del proceso aplicable.

## Estructuras de gobernanza responsables

Un grupo, registro o servicio compatible con CLC- puede ser administrado por una fundación sin fines de lucro, cooperativa, grupo comunitario, federación, empresa, multisig, agencia pública, consejo institucional, sistema de votación en cadena u otra estructura responsable. Cualquiera que sea la estructura elegida, los participantes deben poder determinar:

- que tenga autoridad para tomar y ejecutar decisiones;
- la forma en que los activos, los emisores y los participantes son admitidos, revisados, suspendidos o eliminados;
- la forma en que se establecen y cambian las valoraciones, tarifas, límites, reservas, garantías y otros ajustes materiales;
- cuáles dependencias o contratos pueden ser actualizados, sustituidos, suspendidos o cerrados de forma permanente;
- la forma en que se divulgan y manejan los conflictos de intereses;
- los registros, avisos, aprobaciones y períodos de revisión aplicables;
- cuáles son los poderes de emergencia y cómo se revisa su uso; y
- la forma en que los participantes pueden quejarse, salir, migrar o abordar obligaciones no resueltas.

Las normas publicadas deben corresponder a las competencias disponibles en los contratos y servicios pertinentes. La gobernanza debe mantener las decisiones esenciales transparentes y auditables y no debe describir la convertibilidad, la liquidez, los rendimientos, los seguros, las reservas o las garantías en términos más amplios de lo que la parte responsable realmente puede proporcionar.

## Opciones de gobernanza técnica

Cuando el voto simbólico sea apropiado, una implementación puede utilizar [OpenZeppelin Gobernador](https://docs.openzeppelin.com/contracts/4.x/api/governance) contratos y una interfaz como Tally. Otras implementaciones pueden basarse en aprobaciones multisig, resoluciones de cooperación, decisiones de la junta directiva, mandatos de agencias públicas o procesos híbridos.

Estas herramientas son opcionales. La CLC App pública ofrece actualmente enrutamiento en la misma cadena iniciado por los participantes mediante CLC Core, pero eso no implica votación mediante tokens, reequilibrio automático, compensación, seguros compartidos, programas de liquidez de red ni gobernanza central por parte de GEF. Cada despliegue debe identificar a quienes realmente toman las decisiones, sus contratos, proveedores de servicios y políticas.

## Acción de interfaz y estado en cadena

Un operador de aplicación o administrador de registro puede ocultar, marcar, suspender o eliminar un elemento de una interfaz. Dicha acción no necesariamente interrumpe un contrato inteligente, revoca una transacción completada, elimina un registro de la cadena de bloques pública, elimina un saldo o cumple una obligación entre usuarios. Los planes de gobernanza deben distinguir los controles de interfaz de las autoridades que existen dentro de la cadena y de las obligaciones legales que continúan fuera de la cadena.

Para un diseño más amplio, véase el Libro Blanco [Capítulo Mecánica de la gobernanza](/es/white-paper/chapter-11-governance-mechanics).

El **Límite de crédito** de un Fondo regula los intercambios entrantes de un Vale, utilizando las tenencias reales más el importe entrante. Una aportación directa puede elevar las tenencias por encima del límite; entonces no puede entrar más cantidad de ese Vale mediante intercambio hasta que haya margen suficiente. El Gestor debe revisar las tenencias inesperadas o no admitidas sin tratar su recepción como aprobación, respaldo o promesa de devolución. Los intercambios salientes admisibles y las retiradas autorizadas aún pueden reducir el inventario.

El control por multifirma comparte la autoridad sobre el contrato según el umbral de firmas configurado. Una propuesta no se ha ejecutado por el mero hecho de presentarse o confirmarse: comprueba el estado de ejecución. Las modificaciones del catálogo autorizadas por separado y las aportaciones directas no requieren automáticamente el mismo cuórum. La responsabilidad del Emisor y la del Gestor siguen siendo distintas de la dirección que ejerce el control técnico.
