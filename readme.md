# Simulador de Gobierno de Datos: El Teléfono Roto Corporativo

Un taller de gamificación diseñado para exponer los dolores reales de la falta de gobierno de datos, los silos de comunicación entre Negocio y Tecnología, y el impacto de la deuda técnica en el cumplimiento regulatorio (Habeas Data) y la rentabilidad.

## Objetivo del Juego
Demostrar mediante estrés operativo por qué las iniciativas de datos fracasan cuando se prioriza la rapidez sobre la calidad. Los equipos deberán resolver una petición directiva de alto nivel lidiando con bases de datos *legacy* crípticas, presupuestos limitados y reglas de comunicación estrictas.

---

## Roles del Equipo
El juego requiere equipos de 4 personas con comunicación restringida (Top-Down):

1. **C-Level (Director):** Dueño del presupuesto ($1,000). Define la estrategia y el "Qué", pero tiene prohibido hablar de tecnología.
2. **Middle Manager de Negocio:** Traduce la directriz del C-Level a un contrato de datos, pensando en el impacto comercial.
3. **Middle Manager Técnico:** Defiende la arquitectura. Advierte sobre la deuda técnica y traduce las necesidades a un Backlog (Ticket) para el desarrollador.
4. **Individual Contributor (IC / Desarrollador):** Aislado del negocio. Ejecuta el código en Databricks lidiando con los datos sucios reales.

---

## Requisitos Previos

* **Para el Facilitador (Game Master):**
  * Python 3.8+ y `pandas` instalados (para generar los datos).
  * Cronómetro.
  * Hojas impresas (Canvases, Billetes de juego, Misiones).
* **Para el Desarrollador (IC):**
  * Cuenta gratuita en [Databricks Community Edition](https://community.cloud.databricks.com/).
  * Conocimientos básicos/intermedios de Python (`pandas`) o SQL.

---

## 📂 Estructura del Repositorio

| Archivo / Carpeta | Descripción |
| :--- | :--- |
| `generador_datos.py` | Script generador de los 40,000 registros "sucios" y crípticos. |
| `Tools/limpieza_datos_estricta.py` | ETL del Game Master. Se ejecuta si un equipo compra "Calidad de Datos". |
| `Tools/catalogo_de_datos.md` | Diccionario de datos para traducir los sistemas legacy. (Se vende en el juego). |
| `Canvas/` | Formatos de comunicación (Directriz, Contrato de Datos, Backlog, Escalada). |
| `Data_Cruda/` | Archivos CSV iniciales (`KDW_LN_MASTER.csv`, `SF_ACC_NOTES.csv`). |

---

## La Economía del Juego (Presupuesto Inicial: $1,000)
El C-Level debe decidir en qué invertir para evitar multas millonarias en el *Demo Day*:

* **Catálogo de Datos ($300):** Revela las fórmulas matemáticas y el significado de las columnas crípticas.
* **Calidad de Datos ($400):** Entrega el CSV limpio estructuralmente (sin duplicados y con flag legal).
* **Licencia de IA ($200):** 3 minutos de acceso a un LLM para generar código o redactar requerimientos.
* **Minutos Rompe-Silos ($100):** 1 minuto de comunicación hablada entre roles que no tienen permitido interactuar.

---

## 🚀 Guía de Ejecución Rápida (Para el Facilitador)

1. **Setup:** Ejecuta `python generador_datos.py` para crear los CSV. Entrégalos a los ICs para que los carguen en Databricks.
2. **Kick-off (10 min):** Explica las reglas. Entrega los $1,000 físicos al C-Level y su carta de misión secreta.
3. **Cascada (15 min):** La información baja a través de los Canvases (C-Level -> MM Negocio -> MM Técnico -> IC).
4. **Sprint (10 min):** El IC codifica en silencio. Los Managers preparan sus planes de acción y defensas de auditoría.
5. **Escalada Bottom-Up (5 min):** El IC levanta alertas de riesgo técnico. El equipo suplica presupuesto al C-Level mediante el Canvas 4.
6. **Demo Day (15 min):** El C-Level expone a la junta. El IC proyecta la pantalla. El Facilitador juzga si hay multas por Habeas Data o errores de rentabilidad.

---
*Diseñado para entrenar líderes en Gobierno de Datos, Arquitectura y Estrategia Analítica.*