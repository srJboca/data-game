# DICCIONARIO DE DATOS (DATA CATALOG)

**Clasificación de la Información:** Uso Interno / Confidencial  
**Nivel de Acceso Requerido:** Individual Contributor (Data Engineer / Data Analyst)  
**Entorno de Ejecución:** Databricks (Python/pandas/SQL)

Este catálogo describe la metadata, estructura y reglas de calidad de los datos crudos extraídos de nuestros sistemas legacy. Su uso es indispensable para programar las transformaciones correctas y evitar reportes erróneos.

---

## ENTIDAD 1: `KDW_LN_MASTER.csv`
**Origen:** Sistema Core Bancario (AS400 - Legacy)  
**Descripción:** Contiene el portafolio de créditos desembolsados y su estado de cartera actual.

| Columna Legacy | Significado de Negocio | Tipo de Dato | Reglas de Transformación Obligatorias (ETL) |
| :--- | :--- | :--- | :--- |
| `CIF_NO` | ID de Cliente | `int64` | Llave primaria para cruces. |
| `DISB_AMT` | Monto Desembolsado | `float64` | Valor total del crédito prestado. No requiere transformación. |
| `INT_RT_VAL` | Tasa de Interés | `string` | **[⚠️ ALERTA DE CALIDAD]**: El sistema permite texto libre. Contiene porcentajes ('24%') y decimales ('0.02').<br>**Regla de limpieza:** Quitar el '%' y convertir a decimal (`float`). Si el número resultante es mayor a 1, dividir entre 100. |
| `RT_TYP_CD` | Tipo de Tasa | `string` | **[⚠️ ALERTA FINANCIERA]**: Códigos de periodicidad.<br>`M` = Mensual<br>`NMV` = Nominal Mes Vencido<br>`A` = Anual<br>`EA` = Efectiva Anual<br>**Regla Matemática:** Si el código es `M` o `NMV`, debes aplicar la fórmula de interés compuesto para llevarla a Efectiva Anual: `TEA = (1 + tasa_limpia)**12 - 1`. |
| `DPD_CNT` | Días de Mora | `float64` | **[⚠️ ALERTA DE SISTEMA]**: Contiene valores nulos (`NaN`) y negativos por errores de migración histórica.<br>**Regla de imputación:** Todo valor nulo o menor a cero debe ser reemplazado por `0`. |

---

## ENTIDAD 2: `SF_ACC_NOTES.csv`
**Origen:** Plataforma de Servicio al Cliente (Salesforce / CRM)  
**Descripción:** Contiene el historial transaccional de interacciones con los asesores del call center.

| Columna Legacy | Significado de Negocio | Tipo de Dato | Reglas de Transformación Obligatorias (ETL) |
| :--- | :--- | :--- | :--- |
| `CIF_NO` | ID de Cliente | `int64` | Llave foránea.<br>**[⚠️ ALERTA MULTIPLICIDAD]**: Un cliente tiene múltiples registros históricos en esta tabla (Relación 1:N). Si haces un `JOIN` directo, multiplicarás el dinero de la cartera. |
| `CALL_TS` | Fecha y Hora | `datetime` | Fecha exacta de la llamada del cliente.<br>**Regla Estructural:** Debes ordenar el dataset por esta columna y quedarte **ÚNICAMENTE con la última fila** (la llamada más reciente) por cada cliente antes de cruzarla con la cartera. |
| `ACC_STAT` | Estado del Cliente | `string` | **[CÓDIGOS]**:<br>`ST_A` = ACTIVO<br>`ST_I` = INACTIVO. |
| `TXT_FLD_99` | Observaciones CRM | `string` | **[⚠️ RIESGO LEGAL: HABEAS DATA]**: Notas en texto libre de los asesores.<br>**Regla de Cumplimiento:** No existe un botón de Habeas Data. Debes buscar mediante Regex o filtros de strings intenciones de cancelación como: *"revoc", "borrar", "no autorizo", "cancelar tratamiento", "no me vuelvan a contactar"*. El incumplimiento genera multa regulatoria. |