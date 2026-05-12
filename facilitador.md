# MANUAL DEL FACILITADOR (GAME MASTER)
**Simulador de Gobierno de Datos: El Teléfono Roto Corporativo**

Este documento es tu guion maestro. Como Facilitador, tu objetivo no es ayudar a los equipos a ganar, sino **gestionar el estrés operativo**. Debes ser estricto con los tiempos, cobrar implacablemente por las herramientas y usar los errores de comunicación para generar momentos de aprendizaje (Aha! moments).

---

## RESUMEN DE TIEMPOS (60 - 75 Minutos Totales)
*   **Fase 0:** Setup Técnico (Antes de iniciar)
*   **Fase 1:** La Cascada / Top-Down (15 Minutos)
*   **Fase 2:** El Sprint y Caos Técnico (10 Minutos)
*   **Fase 3:** La Escalada y Aprobación (10 Minutos)
*   **Fase 4:** El Hotfix / Integración (10 Minutos)
*   **Fase 5:** Demo Day y Retrospectiva (15 Minutos)

---

## FASE 0: SETUP TÉCNICO E INICIO
*(Se realiza mientras la gente se acomoda)*

1. **Asegura la tecnología:** Verifica que todos los *Individual Contributors (ICs)* tengan Databricks abierto con su clúster encendido y los archivos `KDW_LN_MASTER.csv` y `SF_ACC_NOTES.csv` cargados.
2. **Asigna roles:** En cada mesa de 4 personas, define quién es C-Level, MM Negocio, MM Técnico e IC.
3. **Entrega de Materiales:**
   * Al **C-Level:** Entrégale $1,000 en billetes físicos y una Carta de Misión al azar boca abajo.
   * A los **Middle Managers:** Entrégales los Canvases impresos 2, 3 y 4.
4. **Declaración Inicial (Lee en voz alta):**
   > *"Bienvenidos. Hoy operan como la jerarquía de un banco. Tienen un problema crítico de negocio y 1 hora para resolverlo. Sus sistemas legacy están rotos. C-Levels, ustedes tienen el dinero y la responsabilidad legal, pero NO pueden hablar con tecnología. Desarrolladores, operan a ciegas en el Data Lake. Comienza el juego."*

---

## FASE 1: LA CASCADA (TOP-DOWN) [15 Minutos]
*El silencio debe reinar mientras los requerimientos bajan por la cadena de mando.*

*   **[Minuto 0-5] - Canvas 1:** El C-Level lee su misión y llena la directriz. Pasa el papel al MM de Negocio.
*   **[Minuto 5-10] - Canvas 2 (Contrato de Datos):** El MM Negocio y el MM Técnico negocian. 
    *   *Tip del GM:* Camina por las mesas. Si el MM Técnico no está advirtiendo que los datos son un desastre, acércate y dile: *"¿Ya le dijiste a Negocio que las tasas son texto y no tienes botón de Habeas Data?"*.
*   **[Minuto 10-15] - Canvas 3 (Backlog):** El MM Técnico escribe las instrucciones matemáticas y se las entrega físicamente al Desarrollador (IC). 
*   **Corte de comunicación:** A partir de este momento, está prohibido hablar entre los niveles.

---

## FASE 2: EL SPRINT Y CAOS TÉCNICO [10 Minutos]
*Mientras el desarrollador sufre, la gerencia prepara su defensa.*

*   **El Desarrollador (IC):** Intenta codificar. Se estrellará con columnas crípticas (`RT_TYP_CD`), registros duplicados por fecha y tasas mezcladas con texto.
*   **La Gerencia (Misiones Paralelas):** Asegúrate de que los C-Levels y MMs estén llenando la sección B de sus Canvases (preparando su "Pitch a la Junta" o su "Defensa de Auditoría").
*   **Inyección de Caos (Opcional):** Acércate a un C-Level y dile: *"Soy la Superintendencia Financiera. Su equipo técnico está procesando datos en este momento. ¿Me puede garantizar firmemente que no están tocando a clientes que revocaron el Habeas Data?"* (Disfruta su pánico).

---

## FASE 3: LA ESCALADA (BOTTOM-UP) [10 Minutos]
*La venganza del área técnica.*

*   **[Minuto 25]:** Grita: *"¡Manos fuera del teclado! Tiempo de Retrospectiva de Urgencia. ICs, tomen el Canvas 4 y quéjense."*
*   **[Minuto 25-27]:** El IC le reclama al MM Técnico los bloqueos de los datos.
*   **[Minuto 27-30]:** El MM Técnico traduce esto a riesgo operativo y se lo pasa a Negocio.
*   **[Minuto 30-33]:** El MM Negocio va donde el C-Level y le exige presupuesto: *"Si no compramos Calidad de Datos, nos van a multar."*
*   **[Minuto 33-35] - La Tienda:** El C-Level debe venir a tu mesa (El Facilitador) a comprar. 
    *   **Catálogo ($300):** Entrega el archivo `.md` impreso o digital.
    *   **Calidad de Datos ($400):** Ejecuta el script de limpieza estricta en tu PC y envíales el `datos_maestros_limpios.csv`.
    *   **IA ($200):** Entrégales la hoja de Prompts.

---

## FASE 4: EL HOTFIX / INTEGRACIÓN [10 Minutos]
*Última oportunidad para salvar el negocio.*

*   **[Minuto 35-45]:** El desarrollador (IC) recibe las herramientas aprobadas (o no recibe nada si el C-Level fue tacaño). Tiene exactamente 10 minutos para corregir su código en Databricks y llegar a un número final.
*   Sé implacable con el cronómetro. Si no terminan, presentarán "Error 500" a la junta.

---

## FASE 5: DEMO DAY Y RETROSPECTIVA [15 Minutos]
*El momento de la verdad.*

1.  **El Pitch:** Equipo por equipo, el C-Level tiene 1 minuto para leer su misión original y justificar en qué gastó (o ahorró) la plata.
2.  **La Realidad:** El IC proyecta la pantalla con su número final.
3.  **El Juicio (Tu rol):**
    *   Pregunta al IC: *"¿Agrupaste las llamadas del CRM por fecha para dejar solo la más reciente?"*. Si dice NO: *"Acabas de triplicar la deuda del banco. Tu reporte financiero es falso."*
    *   Pregunta al IC: *"¿Cómo filtraste el Habeas Data?"*. Si no lo hizo bien: *"La Superintendencia acaba de multar al banco por contactar clientes revocados. C-Level, estás despedido."*
    *   Pregunta sobre las tasas: *"¿Convertiste la tasa M y NMV usando interés compuesto?"*. Si solo quitaron el '%', el cálculo de usura o rentabilidad estará mal.

### PREGUNTAS DE CIERRE (Reflexión para toda la sala)
*   **Al C-Level:** *"¿Qué sentiste al depender legalmente de un código que no entiendes y de datos que estaban rotos desde el inicio?"*
*   **A los Middle Managers:** *"¿Por qué fue tan difícil acordar el Canvas 2? ¿Qué se pierde en la traducción entre negocio y técnica?"*
*   **A todos:** *"Si en lugar de una suma hubiéramos intentado entrenar un modelo predictivo de IA sobre esos datos crudos, ¿qué hubiera pasado? La IA es inútil sin Gobierno de Datos."*

---

## ANEXO: LISTA DE PRECIOS DE LA TIENDA
Mantenla visible en la sala (en un tablero o proyector).
*   **Catálogo de Datos ($300):** Diccionario que explica qué significan los códigos legacy y entrega las fórmulas financieras de conversión.
*   **Calidad de Datos ($400):** ETL que elimina duplicados por fecha histórica y crea un flag exacto (True/False) de Habeas Data.
*   **Licencia IA ($200):** Plantillas de prompts pre-aprobadas para generar código en 3 minutos.
*   **Minutos Rompe-Silos ($100):** Permite 1 minuto de conversación hablada libre entre el C-Level y el IC.