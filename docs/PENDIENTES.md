# 📌 PENDIENTES & HOJA DE RUTA, TIP DIRECCIÓN & TELEFONÍA CLOUD

Este documento mantiene el estado de verificación, roadmap, acuerdos y deuda técnica para la cuenta corporativa de **TIP México** y la infraestructura de telecomunicaciones cloud.

---

## 🏛️ 0. Arquitectura Canónica & Directrices de Fase 1 (Septiembre - Octubre 2026)

* **Fase 1 Estricta, Cero Inteligencia Artificial & Plantilla Ajustada (6 FTEs):** La operación inicial para TIP México se basa **exclusivamente en agentes humanos dedicados en piso (6 FTEs)** (5 agentes de piso + 1 supervisor/híbrido) atendiendo 2 canales: Voz (2,800 llamadas/mes) y Correo (500 tickets/mes). Queda estrictamente excluida cualquier automatización con IA en esta primera fase.
* **Exclusión de Canal WhatsApp (Acuerdo Comercial TIP):** El cliente TIP México determinó retener la atención del canal WhatsApp directamente en su plataforma Zenvia; **Telat NO operará WhatsApp**, concentrando el 100% de la plantilla de 6 FTEs en Voz y Correo/Salesforce.
* **Gobernanza White-Label Absoluta:** De cara a TIP México, **Telat Group es el proveedor único e integral** tanto del talento BPO como de la plataforma tecnológica y de telecomunicaciones. TIP México no debe tener conocimiento de la existencia del carrier tecnológico. El carrier actúa exclusivamente como partner tecnológico back-to-back con Telat.
* **Gobernanza Comercial y de Operaciones:** La dirección comercial y operativa del proyecto está a cargo de **Mauricio Cruz** (Director de Operaciones, en funciones de Dirección Comercial). La subdirección operativa está a cargo de **Ricardo García** (Subdirector de Operaciones). Enlace tecnológico y telecomunicaciones liderado por **Ricardo Morales** (Gerente de TI, Enlace y Comunicaciones).
* **Infraestructura de Telecomunicaciones Cloud (Voz & Telecom):** Se provee la suite unificada en conmutador cloud que abarca:
  1. Troncales SIP y softphones para telefonía de voz (2,800 llamadas/mes, 6 agentes concurrentes).
  2. Mapeo y preservación de cabeceras DNIS para las 9 líneas telefónicas (8 líneas 800 y 1 local CDMX).
  3. Call Intelligence & Analytics para grabación y auditoría de voz al 100%.
  4. (Nota: Queda cancelado el requerimiento de broker/conector de WhatsApp Business API).

---

## 🔴 1. VERIFICACIONES PENDIENTES EN CALIENTE (seguras, no urgentes)

> 💡 **Validación Rápida con 1 Clic en Obsidian:** Haz clic directamente sobre la casilla `[ ]` para marcarla como `[x]` una vez probada en producción.

- [x] **P-01: Generación de Pliego Técnico para Telefonía Cloud (v1.3):** Documento `docs/interno/brief-tecnico-telefonia.html` calibrado en 2 páginas Carta para PDF con 6 FTEs y exclusión de WhatsApp. (Validado)
- [x] **P-02: Alineación de Alianza Estratégica:** Definición de roles (Telat BPO = 6 agentes en piso; Telecomunicaciones Cloud = DIDs, Cloud CommServer, Call Intelligence). (Validado)
- [x] **P-03: Gobierno de Memoria:** Registro permanente de **Mauricio Cruz** (Director de Operaciones, en funciones de Dirección Comercial), **Ricardo García** (Subdirector de Operaciones), **Ricardo Morales** (Gerente de TI, Enlace y Comunicaciones) y contrapartes de carrier en gobernanza interna. (Validado)
- [x] **P-04: Pruebas de Telefonía Exitosas con TIP:** Validación de viabilidad de desvío (call forwarding) a través de troncales SIP hacia cabeceras de conmutador cloud. (Validado)
- [x] **P-05: Definición de Requerimientos Técnicos para TIP México:** Formulación de solicitud técnica precisa (inventario de 800 y DNIS en SIP Header). (Validado)

---

## 🟡 2. Respuestas Oficiales del Cliente (TIP México)
- [x] **Inventario de Líneas 800 & Locales Recibido:** Mapeo de 9 líneas de entrada oficiales (8 líneas 800 y 1 línea local directa CDMX):
  - `Bitcar`: **800 999 2136**
  - `OFS`: **55 5093 7300** (Línea local CDMX)
  - `CARNOT`: **800 122 7668**
  - `CHIREY`: **800 649 0084**
  - `JAC`: **800 649 0751**
  - `MG`: **800 999 2057**
  - `KIA`: **800 999 1151**
  - `TIP MÉXICO`: **800 908 6700** (Conmutador General)
  - `GCO`: **800 967 0527**
- [x] **Gobernanza de IVR Aclarada (TIP México administra su IVR):**
  - TIP aloja y gestiona su propio IVR de bienvenida (Menú: *Opción 1: Atención a Clientes* / *Opción 9: Cabina de Siniestros*).
  - **Alcance Operativo TELAT:** TELAT atiende exclusivamente **Opción 1** (Siniestros queda fuera del alcance y lo atiende TIP vía transferencia a Cabina).
  - **TELAT NO tiene que replicar ni administrar el IVR de bienvenida.** TIP coordina el desvío directo hacia la troncal de TELAT preservando el identificador.
- [x] **Confirmación de Mapeo de 9 Líneas 800 & Locales:** Inventario de las 9 líneas canónicas totalmente confirmado y acordado para aprovisionamiento.
- [x] **Exclusión de WhatsApp Acordada con TIP:** TIP retiene el canal WhatsApp en su plataforma Zenvia; Telat no lo operará ni aprovisionará licencias.
- [x] **Gestión de Correo Electrónico (Salesforce Service Cloud):**
  - La atención de `contactcenter@tipmexico.com` NO se gestiona en bandeja de correo tradicional, sino mediante tickets en **Salesforce Service Cloud** provisto por TIP con accesos y plantillas tras capacitación.
  - **Estatus Operativo:** Laura Mercado y el equipo directivo de TIP México auditan y gestionan directamente los correos/casos dentro de Salesforce; Telat NO requiere generar ni entregar reportes de tickets por este canal.
- [x] **Contratación y Formalización Operativa de Plantilla (Completado 20-Oct-2026):** La formalización y firma de contratos de los agentes en piso quedó completada desde el segundo día de operaciones (20 de octubre).
- [x] **Dimensionamiento Económico Consolidado (6 FTEs):** Ajuste de estructura comercial a 6 posiciones humanas en vivo acordado con Dirección de Operaciones y Comercial.
- [x] **Arranque Oficial de Capacitación Presencial (Lunes 5 de Octubre, 10:00 a.m.):**
  - **Instructora:** Laura Mercado (`laura.mercado@tipmexico.com`) de TIP México impartió el curso presencial en instalaciones de TELAT.
  - **Horario Oficial:** Lunes a Viernes de 10:00 a.m. a 5:00 p.m.
  - **Gobernanza Operativa:** Alineación directa liderada por **Mauricio Cruz** (Operations Director) en coordinación con Ricardo García (Subdirector de Operaciones), Ricardo Morales (TI) y Lic. Julio Torres (Legal).
- [x] **Estrategia y Contingencia de Talento: Arranque con 7 Candidatos TELAT:**
  - Capacitación arrancó con 7 candidatos nuevos contratados directamente por TELAT bajo acuerdo de Mauricio Cruz y Laura Mercado.
- [x] **Acuerdo Ejecutivo de Reportes Semanales con Memo Llantada (Director General TIP México - 12-Nov-2026):**
  - **Resultado de Sesión:** Presentación de comité ejecutivo con Memo Llantada, Laura Mercado y Alejandrina Sánchez completada con éxito total.
  - **Nuevo Entregable Semanal Formalizado:** A partir del cierre de la **Semana 4 (09 al 13 de Noviembre)**, cada lunes (o martes tras día inhábil), junto con el reporte en Excel (`layout_data_repli_<semana>.xlsx`) enviado a Laura Mercado, se entregará a Memo Llantada la **actualización de la lámina ejecutiva única de datos acumulados (Slide 1: Macro-Historia)** incorporando la semana vencida completa.
  - **Entrega Semana 4 Compilada (15-Nov-2026):** Generado `layout_data_repli_09_al_13_nov_2026.xlsx` y la lámina ejecutiva `slide_semanal_tip_09_al_13_nov_2026.pdf` (HTML y PDF) con la evolución de 4 semanas limpia y sin fila de consolidado, listo para entrega el martes 17 tras el puente festivo.

---

## 📞 3. Implementación PBX, Telecomunicaciones & Ventana de Corte (Octubre 2026)
- [x] **Interconexión PBX y Troncal a Servidor Propio (14-Oct-2026):** Ricardo Morales confirmó la migración exitosa de la troncal SIP a servidor propio con IP definitiva (mismas credenciales). Cero pendientes de interconexión física/red.
- [x] **Aprovisionamiento y Prueba de 9 Desvíos PBX de Cola (9001 a 9009):** Desvíos y transferencias de colas operativas y probadas en ambos sentidos: saliente Telat -> TIP y entrante TIP -> Telat recibida exitosamente en el desvío 9005 (KIA). Las extensiones físicas de softphone Bria asignadas a los asesores corresponden a la serie 2000 (Supervisor: 2001; Asesores: 2002 a 2007).
- [x] **Migración Total de las 9 Líneas Telefónicas (Completado 30-Oct-2026, 18:40 h):** Las 8 líneas secundarias (Bitcar, OFS, CARNOT, CHIREY, JAC, MG, KIA, GCO) migraron inicialmente a la troncal Telat, y la migración definitiva del Conmutador General de TIP México (800 908 6700) se completó con éxito el viernes 30 de octubre a las 18:40 h aproximadamente. El 100% de las 9 líneas canónicas opera en producción bajo la troncal Telat.
- [x] **Resolución y Captura de Caller ID / DNIS (Resuelto en Operación Semanas 1 y 2):** Se validó que el conmutador captura e inyecta en los registros CDR el número de origen del cliente (columna Número) y la cola de entrada específica (8002, 8003, etc.). Se mantiene monitoreo en softphones Bria para asegurar que el agente reconozca la marca y el speech adecuado.
- [x] **Horario de Operación Oficial (Lunes a Viernes / Sábados Descartados):** Laura Mercado y la dirección de Operaciones confirmaron que el servicio opera exclusivamente de Lunes a Viernes en sus horarios establecidos. Los sábados quedan formalmente descartados (tráfico residual de ~10 llamadas y áreas resolutivas de TIP cerradas; carece de lógica operativa). WFM y todas las áreas internas de Telat ya fueron debidamente actualizadas.
- [x] **Música y Audio Institucional en Espera Operativo (Resuelto 16-Oct-2026):** El audio y música de espera quedó configurado y activo desde las pruebas iniciales del 16 de octubre y validado en el arranque de producción. Cero pendientes en este rubro.
- [x] **Activación de Cuentas de Plataforma y Protocolo 2FA (Resuelto 28-Oct-2026):** Cuentas de agentes activas en Salesforce Service Cloud. El protocolo 2FA quedó formalmente resuelto mediante la entrega de una tablet física corporativa dedicada entregada por Ricardo Morales (TI), eliminando el uso de celulares personales en piso de operaciones.
- [x] **Entrega de Dispositivo Físico 2FA por Ricardo Morales (Resuelto 28-Oct-2026):** Jatzyri Yepez (Gerente de Capacitación) notificó la necesidad de hardware para la autenticación 2FA de los agentes en TIP. Se entregó una tablet dedicada específicamente para la campaña de TIP México (liberando el equipo en préstamo de Carvana).
- [x] **Homologación de Marcación Interna (Serie 7100+):** Confirmada y operando en producción. Regla de extensiones de cuatro dígitos que inician con 7 hacia la red interna de Telat y TIP habilitada y funcionando en transferencias de piso. Cero incidencias.

---

## 🔵 4. Siguientes Pasos de Telecomunicaciones & Conmutador Cloud
- [x] **Mapeo de 9 Líneas Integrado:** Cabeceras y DIDs listos para aprovisionamiento de troncal SIP con preservación de DNIS.
- [ ] **Aprovisionamiento Final de Troncal y DIDs:** Ejecutar la configuración de softphones adicionales una vez formalizada la firma del contrato con TIP.
- [x] **Requerimiento 1: Blaster Interactivo de Llamadas Salientes (En Producción desde 16-Dic-2026):**
  - **Estatus:** Activo en producción en VoiceCast (`contact.n2a.mx/voicecast/#/campana/3`, campaña `BASE TENENCIAS 2027`, 3,903 contactos válidos).
  - **Mecanismo:** El blaster ejecuta llamadas automáticas con mensaje informativo y menú DTMF (Tecla 1 pago directo, Tecla 2 gestión TIP, Tecla 3 transferencia en caliente a Cola 8999), más detección automática de buzón de voz agregada el 17-Dic-2026.
  - **Reportería:** Automatizada mediante `scripts/telat_voicecast.js` y `scripts/generar_excel_tenencias.py`.
- [ ] **Requerimiento 2: Exploración de Monitoreo en Vivo de Llamadas:**
  - **Objetivo:** Consultar la factibilidad técnica y operativa para habilitar monitoreo en tiempo real sobre conmutador cloud (escucha silenciosa / *silent monitoring*, susurro / *whisper* para coaching en vivo, o intervención / *barge-in* para supervisores y calidad).
- [x] **Requerimiento 3: Habilitación y Reporte CDR de Marcación Saliente Manual a 10 Dígitos (Outbound):**
  - **Ticket Oficial en Soporte:** **`#225590`** (`[TIP México] Registro y reporte CDR de llamadas salientes manuales (Outbound)`), creado el 22-Oct-2026, 4:46 p. m.
  - **Estado:** Completado y validado en producción.
  - **Alcance formalizado:** Marcación manual directa a 10 dígitos desde softphone/panel exclusiva para seguimiento de tickets y siniestros por los agentes de piso. En Semana 2 se validaron 88 llamadas manuales salientes con reporte diario entregado.
- [x] **Requerimiento 4: Transferencia Crítica de Llamadas a Cabina de Siniestros (Marcación Rápida `237` Validada):**
  - **Solicitante Cliente:** Alejandrina Sánchez (`alejandrina.sanchez@tipmexico.com`, Analista de Experiencia del Cliente) con copia a Laura Mercado.
  - **Destino Crítico:** Cabina de Siniestros de TIP México: **`55 4195 6614`**.
  - **Resolución y Pruebas (28-Oct-2026):** En coordinación entre telecomunicaciones y Ricardo Morales (TI Telat), se configuró y validó la marcación rápida con el código **`237`** en softphone Bria, confirmando que las llamadas se enlazan correctamente hacia el número `55 4195 6614`.
- [x] **Requerimiento 5: RONA y Auto-pausa por Llamada no Contestada (Liberado y Validado en Producción, 29-Oct-2026):**
  - **Origen:** Gestión telefónica directa de Ricardo García con soporte del conmutador (Javier Jaime / Rosario Sacramento).
  - **Entrega en Producción:** Javier Jaime confirmó liberación el jueves 29-Oct-2026 (1:41 a.m.).
  - **Reglas Validadas en Operación:**
    1. *Auto-pausa:* Si al agente le suena una llamada y no contesta, el conmutador lo pausa al momento en todas sus colas para que la llamada brinque de inmediato a otro agente y el cliente no quede atrapado. En pantalla visualiza «Auto-pausa · No contestó».
    2. *Despausa:* El agente presiona «Estoy disponible» o el supervisor presiona «Liberar» en el tablero (con alerta en tiempo real).
    3. *Módulo de Supervisión:* Pestaña «No contestó» en supervisión activa, generando los reportes `no-contesto-llamadas.csv` y `no-contesto-agentes.csv`.
  - **Validación Operativa:** Rosario Sacramento y Ricardo García confirmaron la visibilidad completa del panel y su funcionamiento en producción.
- [x] **Requerimiento 6: Reporte con Layout oficial TIP México y separación de abandonos (Resuelto Internamente en Telat ETL / Compartido con N2A):**
  - **Contexto Operativo:** El requerimiento central de Laura Mercado (TIP México) consistía en separar con total nitidez en el reporte consolidado por franjas horarias las llamadas atendidas (`Aten.`), las abandonadas por el cliente en cola (`Ab.`) y las llamadas no contestadas o canceladas por flujo/timeout (`Canc.`).
  - **Resolución Interna Telat (100% Autónoma):** Resuelto de forma nativa mediante el motor ETL interno `tip-direccion/scripts/convertir_layout_tip.py`. Las entregas de las Semanas 1, 2 y 3 fueron recibidas y validadas por la clienta con 100% de satisfacción sin depender de desarrollos de N2A.
  - **Alineación con N2A (Prioridad 6 del Pliego):** Se preparó y compartió a Net2Alliance el archivo modelo consolidado con datos reales (`layout_data_repli_ejemplo_referencia_tip.xlsx`) con las 85 columnas y la lógica de franjas horarias para que su equipo de desarrollo cuente con la referencia exacta cuando decidan implementar el botón de exportación directa en su portal, sin urgencia operativa para Telat.
- [x] **Requerimiento 7: Corrección de inicio anticipado de break durante timbrado/llamada (Ticket Oficial #225674 Resuelto y Cerrado, 04-Nov-2026):**
  - **Plataforma afectada:** Consola web de agentes (`contact.n2a.mx/agente`) y módulo de supervisión (`contact.n2a.mx/supervisor`).
  - **Falla detectada (03-Nov-2026):** Al dar clic en Comida/Break durante el ring o llamada activa, el contador arrancaba de inmediato desde el clic sin esperar al colgado (`CALL_END`).
  - **Causa Raíz Diagnosticada por N2A:** Durante el ring, el sistema interpretaba que la llamada aún no iniciaba; por ello, el break arrancaba desde la solicitud aunque la agente contestara después.
  - **Solución Implementada en Producción (04-Nov-2026, 01:31 hrs por Javier Jaime):**
    1. *Break solicitado durante ring y llamada contestada:* El break queda en espera («Break pendiente: Comida») y comienza a correr en ceros al colgar.
    2. *Break solicitado durante ring y llamada no contestada:* El break inicia en ese instante y la llamada salta al siguiente agente por RONA.
  - **Ajuste Retroactivo en Base de Datos e Historial:**
    - N2A auditó 204 breaks contra 366 llamadas (22-Oct al 03-Nov-2026), detectando solo los 2 casos reportados por Telat y corrigiendo los reportes oficiales:
      * *Paola Morales (Ext. 2003):* Comida solicitada 11:01:47, contestó 11:01:57, colgó 11:15:29. Duración ajustada de 32:02 a 18:20 (inicio real 11:15:29, fin 11:33:49).
      * *Paula González (Ext. 2002):* Comida solicitada 11:25:48, contestó 11:25:57, colgó 11:36:48. Duración ajustada de 20:15 a 09:15 (inicio real 11:36:48, fin 11:46:03).
    - El tiempo en llamada ya no se computa como comida y los totales diarios de break del 03-Nov quedaron saneados en pantalla de agente y reportes de supervisión.
  - **Ticket Oficial en Soporte:** **`#225674`** (`https://net2alliance.freshdesk.com/helpdesk/tickets/225674`) — **Cerrado formalmente el 04-Nov-2026 a la 01:56 hrs** con confirmación de Ricardo García y Javier Jaime.
- [ ] **Requerimiento 8: Integración de Webhooks en tiempo real de llamadas y agentes (Requerimiento de Arquitectura N2A):**
  - **Objetivo:** Recibir pings HTTP automáticos de eventos de llamada (entradas, fin, abandonos, timeouts) y estados de agente en `tip-state-controller`.
  - **Aplicación operativa:** Habilitar el semáforo de *Callback Tracker* (cero llamadas perdidas sin devolución) y automatizar reportes diarios/semanales sin descargas manuales de CSV.
  - **Canal de gestión:** Solicitud formal de requerimiento ante Rosario Sacramento (TAM) y Efrén Torres (Ejecutivo de Cuenta).
- [ ] **Requerimiento 9: Protocolo de los 3 Entregables Diarios Solicitados por TIP:**
  1. *Capturas de Agentes Disponibles:* 08:30 am, 10:00 am y 11:00 am (vía WhatsApp).
  2. *Capturas de Reporte de Tráfico:* 12:00 pm, 15:00 pm y 18:00 pm (vía WhatsApp).
  3. *Verificación Matutina de 9 Líneas a 10 Dígitos:* Script `tip-direccion/scripts/Verificar-Lineas-TIP.bat` con protocolo `sip:` creado para Miriam en Bria (Ext. 2001, cuenta `b245@n2a.com.mx`), pendiente de validación en su máquina.
- [x] **Requerimiento 10 / Incidencia de Conectividad: Estabilización de audio entrecortado en campaña TIP (Ticket Oficial #225682 Resuelto y Validado, 09-Nov-2026):**
  - **Plataforma afectada:** Softphones Bria y extensiones SIP de la operación TIP México.
  - **Detección y Reporte de TI (04-Nov-2026, 12:49 hrs):** Ricardo Morales (Gerente de TI Telat) reportó a N2A llamadas entrecortadas en la campaña TIP con capturas de Bria, certificando que el enlace local de Telat operaba limpio sin pérdida de paquetes ni latencia alta.
  - **Diagnóstico Data Center N2A (04-Nov-2026, 16:01 hrs):** N2A confirmó tras pruebas cruzadas que la degradación se debía a problemas de comunicación entre carriers y proveedores de Internet generando latencias elevadas.
  - **Estabilización Notificada (05-Nov-2026, 09:31 hrs):** N2A confirmó la estabilización de conectividad en las extensiones y solicitó retroalimentación de la operación.
  - **Resolución y Cierre Validado en Piso (09-Nov-2026):** Ricardo García validó en piso que la calidad de voz opera nítida y estabilizada en llamadas activas sin cortes ni voz robotizada. Incidencia resuelta.
  - **Ticket Oficial en Soporte:** **`#225682`** (`https://net2alliance.freshdesk.com/helpdesk/tickets/225682`).
- [x] **Blindaje de auto-pausa por pérdida de foco de pestaña (Ticket Oficial #225605 Resuelto en Operación):**
  - **Plataforma afectada:** Consola web de agentes (`contact.n2a.mx/agente`) al interactuar con Salesforce Service Cloud.
  - **Resolución:** Desactivado el flag que marcaba inactivo al asesor al cambiar de pestaña. Validado en producción con los agentes tipificando sin desatenciones erróneas.
- [ ] **Requerimiento 11: Descuento / Exclusión de segundos de locución/mensaje en tiempo de conversación (AHT no inflado):**
  - **Contexto y Diagnóstico:** En las colas de entrada se reproduce una locución/anuncio (whisper de cola o aviso de grabación/bienvenida). Si el conmutador cloud contabiliza el tiempo de conversación (`conversacion_seg` / *Talk Time*) desde que arranca la locución, esos segundos (ej. 3 a 8 segundos por llamada) se suman al tiempo del asesor.
  - **Impacto Operativo:** Al multiplicarse por cientos de llamadas, infla artificialmente el AHT (*Average Handle Time*) en los reportes compartidos con Laura Mercado (TIP México), castigando la métrica de productividad.
  - **Solicitud Técnica para N2A:**
    1. Calibrar el PBX para que el timer de conversación (`Conversación (s)`) comience estrictamente a partir de la conexión de voz bidireccional cliente-agente (post-locución).
    2. O bien, exponer en el CDR la columna desagregada de tiempo de locución previa para descontarla de forma exacta en el ETL de reportería.
  - **Estatus (2026-11-23):** Solicitado en conferencia y correo formal a N2A (Javier Jaime / Efrén Torres); N2A validará en qué punto del flujo cae la locución y si cuenta dentro de `Conversación (s)`.
- [x] **Requerimiento 12: Trazabilidad de Hold y Transferencias en CDR (Ticket Oficial #225604 — Solventado por N2A):**
  - **Contexto:** Auditoría de calidad y WFM (Fabiola Álvarez) para registrar duración de retención (`Hold_seg`, `Hold_conteo`) y derivaciones hacia la marcación rápida `237` (Cabina de Siniestros `55 4195 6614`).
  - **Resolución (2026-11-23):** Verificado en las descargas recientes (`hold-transferencias-llamadas.csv`, `hold-transferencias-detalle.csv`, `hold-transferencias-agentes.csv`): N2A ya entrega conteo y segundos en hold, transferencias y destino `237` (`Número corto`) ligados 1:1 por `Id de llamada` (`Linkedid`). No requiere duplicarse en `llamadas.csv`.
- [x] **Requerimiento 13: Nombre de cola (marca) visible en portal de Contact Center y Softphone (Liberado por Javier Jaime, 09-Nov-2026):**
  - **Origen:** Punto 2 del documento de desarrollo acordado el 27 de octubre con N2A.
  - **Entrega en Producción:** Javier Jaime (Director General N2A) confirmó la instalación el fin de semana del 08-09 de Noviembre.
  - **Funcionalidad para Agentes:** Al sonar la llamada, el portal muestra la marca (`Llamada entrante de BITCAR`). Al contestar aparece junto al número. En el softphone SIP aparece antes del número telefónico (`BITCAR:5512345678` o `TIP GRAL:`).
  - **Funcionalidad para Supervisores:** El tablero en vivo visualiza la marca de cada llamada entrante y a qué agente le está timbrando.
- [x] **Requerimiento 14: Corrección de inconsistencia en Auto-pausa y liberación por supervisor (Ticket Oficial #225696 Resuelto, 07-Nov-2026):**
  - **Plataforma afectada:** Consola web de agentes y supervisor (`contact.n2a.mx`).
  - **Incidencia (05-Nov-2026):** Agente atrapada en auto-pausa (Ext. 2007 Roxana Licona).
  - **Solución N2A (07-Nov-2026, madrugada):**
    1. Si un agente inicia un break estando en Auto-pausa, el break reemplaza a la Auto-pausa (con botón «Terminar break» y cómputo único).
    2. El botón «Liberar» del supervisor remueve siempre la Auto-pausa respetando el break previo si existía.
    3. La plataforma ya no auto-pausa al agente si la llamada sale de la cola en ese mismo segundo por abandono/timeout del cliente, eliminando falsos positivos de «No contestó».
- [x] **Requerimiento 15: Gestión de horarios y auxiliares (Campaña TIP México Inbound, Ticket Oficial #225724 Cerrado, 10-Nov-2026):**
  - **Alcance:** Calibración de horarios y gestión de auxiliares solicitada por Ricardo García.
  - **Resolución:** Implementada en conmutador cloud y cerrada con confirmación de Ricardo García y N2A el 10-Nov-2026 (15:07 hrs).
- [x] **Requerimiento 16: Programación de mensaje fuera de horario para día festivo (lunes 16 de noviembre 2026):**
  - **Gestión:** Solicitado por Ricardo Morales (TI Telat) a soporte N2A.
  - **Resolución (11-Nov-2026):** N2A confirmó la configuración de la locución especial fuera de horario para el lunes 16 de noviembre y el restablecimiento automático para el martes 17 de noviembre en horario habitual. Caso validado y cerrado por TI Telat.
- [x] **Requerimiento 17: Reporte de auxiliares fijos por tipo y detalle de pausas (Prioridad 3 N2A / Ticket #225604 - Liberado y Validado, 12-Nov-2026):**
  - **Entrega N2A:** Javier Jaime notificó la liberación el 12 de noviembre a las 04:01 hrs (CDMX).
  - **Verificación en Piso y Descargas:** Ricardo García auditó las dos nuevas descargas oficiales (`auxiliares-por-agente.csv` y `auxiliares-detalle.csv`):
    1. Las 6 columnas fijas obligatorias (`Comida`, `Baño`, `Capacitación`, `Feedback / Coaching / Meeting`, `Falla técnica`, `Break`) vienen presentes en formato `HH:MM:SS` en todas las filas (incluso en `00:00:00` para agentes sin registro), asegurando la compatibilidad con las macros de Workforce.
    2. El reporte `auxiliares-detalle.csv` registra hora de solicitud, inicio real, fin, duración en segundos y estado vivo (`En curso` / `Terminado`).
  - **Estatus:** Validado, probado y cerrado formalmente con N2A.
- [ ] **Requerimiento 18: Visibilidad de llamadas fuera de horario (fines de semana y festivos):**
  - **Origen:** Respuesta pendiente a Javier Jaime (N2A) por las 23 llamadas que entraron a cola el lunes 16 de noviembre, día festivo, y que ya fueron ocultadas de reportes y pantallas sin borrar los registros.
  - **Frente que abre:** Confirmar que el portal y el CDR conserven y expongan el registro de toda la actividad fuera de la ventana de servicio (fines de semana y días festivos), para tener visibilidad completa de lo que entra en esos rangos.
  - **Restricción:** Esa actividad no debe computar en métricas de abandono, nivel de servicio ni AHT de la operación nominal.
  - **Estatus (2026-11-23):** Conferencia realizada con Javier Jaime y Efrén Torres + correo formal enviado. N2A confirmó factibilidad en una vista/versión separada para seguimiento interno sin afectar métricas nominales.
- [ ] **Requerimiento 19: Tipificaciones (Dispositions) en portal de agentes y `llamadas.csv`:**
  - **Origen:** Junta operativa de Miriam con Memo Llantada; solicitado formalmente a N2A el 2026-11-23 tras conferencia con Javier Jaime y Efrén Torres.
  - **Alcance:** Habilitar en `contact.n2a.mx/agente` (sección de tiempo/estado/auxiliares) las 4 opciones de Laura (*Seguimiento, Solicitud, Quejas, Información*) y exponerlas en `llamadas.csv`. Por definir si aplica solo en llamada activa o también edición posterior por supervisión.
- [ ] **Requerimiento 20: Visualización en vivo de llamadas en hold y contador en tablero de supervisión:**
  - **Origen:** Mencionado por Javier Jaime (N2A) en correo del 13-Nov-2026 (*«ver en el tablero cuándo una llamada está en espera y cuánto tiempo lleva»*) al habilitar el registro de *holds* en base de datos; retomado el 26-Nov-2026 por consulta operativa de supervisión (André Arenas).
  - **Alcance:** Mostrar en tiempo real en el tablero de supervisión (`contact.n2a.mx/supervisor`) cuando una llamada/agente se encuentra en *hold* y el contador en segundos de duración transcurrida (complementando el reporte histórico ya liberado en «Hold y transferencias»).
  - **Estatus (2026-11-26):** Correo de seguimiento enviado a Javier Jaime y Rosario Sacramento (N2A) para confirmar fecha estimada de liberación o formalización en roadmap.
- [x] **Requerimiento 21: Campaña Blaster Tenencia / Refrendo 2027 (VoiceCast N2A, ~4,760 contactos únicos):**
  - **Base y Audio:** Base `Base tenencias_pendiente de respuesta.xlsx` (4,759 filas / 8,782 unidades / 4,768 teléfonos únicos a 10 dígitos). Audio previo en `assets/audio/blaster_tenencia_2027_anasofia_v3.mp3` (por actualizar cierre con menú de 3 opciones DTMF).
  - **Aprobación Comercial (Opción C):** Aprobado con Luis Cortina: `$7,200.00` fijo 30 días (módulo + 5 canales) + `$0.35/min` o fracción contestado (total estimado `$8,832.75 + IVA`; costo N2A `$5,250 + $0.215/min`, est. `$6,253 + IVA`).
  - **Estrategia Operativa y Alcance Actualizado (1:1 Laura Mercado, 02-Dic-2026):** Horario abierto condicionado (`09:00–17:30 hrs`) solo cuando haya asesores libres, cola separada con prioridad al inbound, arranque en `7 días hábiles` tras VoBo, sin retorno a Caller ID, y **menú de 3 opciones DTMF**:
    1. **Opción 1:** Cliente confirma que realizará el pago directamente (registro automático y cierre).
    2. **Opción 2:** Cliente confirma que desea que TIP México gestione el pago (registro automático y cierre).
    3. **Opción 3:** Dudas o hablar con un asesor (transferencia en vivo a cola de asesores).
  - **Estatus (2026-12-23, cerrado):** **Vuelta 1 y Vuelta 2 concluidas (`base_completada`) y reporte final enviado a Laura Mercado (`threadId: 1a27b6cf2d0477e6`).**
    - **Vuelta 1 (`BASE TENENCIAS 2027`, ID `3`, 16–17 dic):** `3,903/3,903` barridos, `2,554` contestadas (`1,054` persona, `1,500` buzón), `1,349` no localizados; Cola 8999: `44/46` contestadas (`249` min extra est.).
    - **Vuelta 2 (`TENENCIA 2027 REMAR`, ID `4`, 21–22 dic 17:00 hrs):** `3,708/3,708` barridos, `3,850` intentos contestados (`1,016` persona: Tecla 1 `33`, Tecla 2 `67`, Tecla 3 `35`, sin tecla `881`; `1,452` buzón; `1,240` no localizados); Cola 8999: `31/32` contestadas (`180` min extra est.; 3 casos previos al ajuste de ruteo del 21 dic quedaron en *Llamadas por regresar*).
    - **Estimado financiero acumulado (ciclo único 30 días, `6,833` min est.):** Costo N2A `$6,719.10 + IVA` (`$5,250` fijo + `$1,469.10` var.) vs. cobro TIP `$9,591.55 + IVA` (`$7,200` fijo + `$2,391.55` var.), margen bruto est. `$2,872.45`.
    - **Cierre y seguimiento posterior:** Reporte final y Excel (`correo_cierre_blaster_remarcado_2026-12-23.html` y `Reporte_Tenencias_2027_Remarcado_2026-12-23.xlsx`) enviados a Laura Mercado el 23-dic-2026. Solo queda seguimiento administrativo externo (respuesta de Laura y conciliación CDR/estado de cuenta con N2A antes de facturar).
- [ ] **Requerimiento 22: Posición Adicional (7mo FTE) — Rebalanceo a Casos/Tickets (Acuerdo 1:1 02-Dic-2026):**
  - **Contexto:** Discutido en la 1:1 del 02-dic-2026 con Laura Mercado: tomar a **uno de los 6 agentes actuales con mayor experiencia en tickets** para dedicarlo 100% a seguimiento de Casos/SLAs, e incorporar al **7mo FTE nuevo como operador de línea** dentro de los 6 de voz (si Roxana cumple su plan de acción, el 7mo FTE se mantiene permanente; si no, cubre la transición).
  - **Próximo Paso:** Alinear propuesta económica formal con Mauricio Cruz (mismo esquema de los 6 FTEs actuales) para presentar a TIP México y detonar reclutamiento/capacitación tras VoBo.
- [ ] **Requerimiento 23: Plan de Acción y Seguimiento con Roxana Licona (Corte Lun 07-Dic-2026):**
  - **Contexto:** Plan de acción arrancado el **lunes 30-Nov-2026**; se aclaró a Laura que el **corte oficial es el lunes 07-Dic-2026** para evaluar avance junto con **Miriam** y determinar si continúa o procede su remoción.
  - **Próximo Paso:** Seguimiento directo con Miriam previo y en el corte del lunes 07-dic.
- [ ] **Requerimiento 24: Seguimiento a Miriam Totomoch — Involucramiento en Piso + CSAT Interno (Google Form Anónimo):**
  - **Contexto:** Compromiso con Laura para que Miriam se involucre más en piso (ayuda, conocimiento de producto, AHT y auditorías).
  - **Google Form Anónimo CSAT Creado (02-Dic-2026):**
    - Link para los 6 agentes: `https://docs.google.com/forms/d/e/1FAIpQLSev2GaeySo-PHapl-YWYxXX1AQqwSsJHqzeblGvOU7wUb8NLQ/viewform`
    - Link de resultados (analytics): `https://docs.google.com/forms/d/19F-1OYEV3n_LUH_zfEzBeQB8X1S0sl7h_vOMbTQe4i0/viewanalytics`
    - Link de edición: `https://docs.google.com/forms/d/19F-1OYEV3n_LUH_zfEzBeQB8X1S0sl7h_vOMbTQe4i0/edit`
  - **Próximo Paso:** Compartir el enlace con los 6 agentes mañana (Jue 03-Dic) y revisar resultados en el corte del lunes 07-dic.
- [ ] **Compromisos de Laura Mercado (TIP México) en 1:1 del 02-Dic-2026:**
  1. [ ] **Pausa de tickets en ausencias:** Cuando un agente no esté disponible, poner sus tickets/asignación en pausa.
  2. [x] **Recordatorio Salesforce (solo lectura):** Enviado el **02-Dic 17:10 CST** en el hilo `1a20ae91496287c3` dando seguimiento a Yanely Ramírez y Hugo López.
  3. [x] **VoBo Blaster Tenencia 2027:** Recibido el **02-Dic 17:55 CST** en el hilo `1a22ece3de677dfc` (pendiente validar nuevo audio con 3 opciones DTMF).
  4. [x] **Respuesta correo ROCKA y Criterio Oficial de Cierre (`1a23956b0a9ed7b9`, 02-Dic 18:38 CST):** Laura confirmó que el caso ROCKA ocurrió durante una incidencia de duplicidad de casos en plataforma y dejó por escrito la **regla canónica de cierre**:
     - Ningún caso debe cerrarse hasta que la solicitud inicial del cliente quede **completamente atendida con resolución confirmada**.
     - Si un área resolutora da seguimiento directo al cliente, **el ticket permanece abierto** y se debe mantener copiado a Atención a Clientes (`contactcenter@tipmexico.com`) en el mismo hilo.
     - Si algún área de TIP muestra resistencia o deja fuera de copia a Atención a Clientes, reportarlo a Laura para refuerzo interno.
- [ ] **Pendiente Jue 03-Dic — Bloqueo de Edición en Salesforce (Nombres, Teléfonos, Correos):** Estatus sí es editable en piso, pero nombres, teléfonos y correos están bloqueados (no se alcanzó a tocar en la 1:1 del 02-dic). Preparar correo mañana para definir permiso o enlace ágil sin escalar a TI/Partner. *(Nota: Sobre SLAs en Salesforce, no están cuadrados y se envían de forma manual; no requiere acción por ahora).*
- [x] **Directorio y Gobernanza de Canales Oficiales, TI & TIP México:**
  - **Gerente de TI, Enlace y Comunicaciones Telat:** Ricardo Morales (`rmorales@telat-group.com`).
  - **Subdirector de Operaciones Telat:** Ricardo García (`rgarcia@telat-group.com`).
  - **Director de Operaciones Telat:** Mauricio Cruz (`mcruz@telat-group.com`).
  - **Contrapartes Operativas TIP México:** Laura Mercado (`laura.mercado@tipmexico.com`) y Alejandrina Sánchez (`alejandrina.sanchez@tipmexico.com`, T: 55 5093 7200 ext. 7649, C: 55 2764 6811).
  - **Línea Directa Cabina de Siniestros TIP:** `55 4195 6614` (Marcación rápida Bria: `237`).

---

## 🔴 5. Deuda Técnica & Backlog
- [ ] **Dinámica Digital de Reforzamiento de Capacitación (Propuesta Memo Llantada — Facturable a TIP, Decisión Lunes 30-Nov-2026):** Definir opción digital (Módulo nativo «Reto Operativo» en `tip-base-conocimiento` vs «Reto Diario Relámpago» vs piloto exprés Quizizz/Forms) para evaluar procesos, casuística y matriz de escalamientos a libro abierto contra reloj sin afectar SLA (6 asesores escalonados) y generar evidencia auditable de premios económicos facturables bajo concepto *reforzamiento de capacitación*. Detalle completo en `tip-base-conocimiento/docs/propuesta_dinamica_reforzamiento_tip.md`.
- [ ] **Acceso a Módulo de Sanciones en Intranet para Supervisión TIP (Revisión 2026-11-25):** Correo enviado el 24-Nov-2026 a **Natacha Alvarez** (`programacion@telat-group.com`) solicitando habilitar `Recursos Humanos > Sanciones` (`telat.mx/intranet/rrhh/sanciones/add`) para **Miriam Alejandra Totomoch Torres** (`mtotomocht@telat-group.com`) con el fin de registrar amonestación verbal en campaña TIP (agente: **Luis Gerardo**, por desconexión / dejar ir llamadas al final de turno). Pendiente validar respuesta y acceso el 25-Nov-2026.
- [ ] **Diseño Formal de Campaña TIP México (Estructura Básica / Procesos):** Trabajar con **Alejandro Valente** (Admin de Procesos y Calidad) el documento de diseño formal de campaña de TIP México *(pendiente estructural de procesos, fuera del alcance del Objetivo 1 Q4 2026)*.
- [ ] **Simulador de Tráfico en Tiempo Real:** Interconectar el dashboard ejecutivo (`index.html`) con APIs de conmutador una vez formalizado el contrato.
- [ ] **Sincronización con Repositorio de Presentaciones:** Homologar documentación en repositorios centralizados de presentaciones si Dirección General requiere acceso.

---

## 🔗 6. Enlaces de Referencia Documental (RFQs Oficiales TIP)
> *Nota: Enlaces guardados exclusivamente para consulta y referencia futura. El contexto operativo vigente se rige por los acuerdos de Fase 1 en la Sección 0.*
- 📄 **RFQ Inicial (Sin IA, Atención Tradicional Humana):** [Google Drive, Archivo Original](https://drive.google.com/file/d/1cksp1mvkVlPeUK5Sw5rgm-FMFvlSx9ZJ/view?usp=drive_link)
- 🤖 **RFQ Secundario (Con IA & Herramientas Operativas):** [Google Docs, Documento con IA y Ecosistema](https://docs.google.com/document/d/12GegljllArpjdFR3eRtZrH7RVJDmL1eFrONFKLCQHvY/edit?usp=drive_link)
