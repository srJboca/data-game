import pandas as pd
import numpy as np
import random

def generar_datos_simulador():
    # Semillas para asegurar que si lo corres dos veces, los datos sean exactamente iguales
    np.random.seed(42)
    random.seed(42)

    NUM_CLIENTES = 10000
    NUM_OBSERVACIONES = 30000

    print("Iniciando la generación de datos para el simulador corporativo...")

    # =====================================================================
    # 1. GENERACIÓN DE CARTERA BANCARIA (KDW_LN_MASTER.csv) 
    # =====================================================================
    print(f"Generando {NUM_CLIENTES} registros del sistema core (AS400)...")
    
    # IDs de cliente desde 100001
    cif_ids = np.arange(100001, 100001 + NUM_CLIENTES)

    df_kdw = pd.DataFrame({
        'CIF_NO': cif_ids,
        'DISB_AMT': np.round(np.random.uniform(1000, 50000, size=NUM_CLIENTES), 2),
        # Trampa: Mezcla de textos y decimales
        'INT_RT_VAL': np.random.choice(
            ['0.02', '24%', '1.5', '2.1%', '0.18', '2.5%', '0.015', '30%'], 
            size=NUM_CLIENTES
        ),
        # Trampa: Códigos que requieren Catálogo para entender su conversión
        'RT_TYP_CD': np.random.choice(
            ['M', 'A', 'NMV', 'EA', 'M'], 
            size=NUM_CLIENTES
        ),
        # Trampa: Nulos y negativos en los días de mora
        'DPD_CNT': np.random.choice(
            [0, 15, 45, 70, 90, 120, np.nan, -2, -10], 
            size=NUM_CLIENTES
        )
    })
    
    df_kdw.to_csv('KDW_LN_MASTER.csv', index=False)
    print("✅ Archivo 'KDW_LN_MASTER.csv' generado exitosamente.")

    # =====================================================================
    # 2. GENERACIÓN DE LOGS DE LLAMADAS CRM (SF_ACC_NOTES.csv) 
    # =====================================================================
    print(f"Generando {NUM_OBSERVACIONES} interacciones del CRM con historial de fechas...")
    
    # Seleccionar clientes al azar con reemplazo para crear la relación 1 a Muchos
    crm_cif_ids = np.random.choice(cif_ids, size=NUM_OBSERVACIONES, replace=True)

    # Garantizar que el estado (ACTIVO/INACTIVO) sea el mismo para el cliente en todas sus llamadas
    estados_posibles = ['ST_A', 'ST_A', 'ST_I'] # Probabilidad de 2/3 de ser Activo
    mapa_estados = {cif: random.choice(estados_posibles) for cif in cif_ids}
    crm_estados = [mapa_estados[cif] for cif in crm_cif_ids]

    # Pool de textos de los asesores del call center
    observaciones_pool = [
        "El cliente está satisfecho con el servicio.",
        "SOLICITO REVOCACIÓN DE DATOS PERSONALES INMEDIATAMENTE.",
        "Llamar después de las 5pm.",
        "Cliente furioso, exige que borren su información de la base de datos.",
        "Actualización de correo electrónico realizada.",
        "Por favor, no me vuelvan a contactar ni usar mis datos para nada.",
        "Interesado en nuevo producto de inversión.",
        "El titular solicita cancelar el tratamiento de sus datos según ley Habeas Data.",
        "Sin novedades en la llamada.",
        "REVOCAR AUTORIZACIÓN DE DATOS.",
        "Cambio de dirección de residencia.",
        "No autorizo el uso de mi información para fines comerciales.",
        "Confirmó datos de contacto."
    ]
    crm_textos = np.random.choice(observaciones_pool, size=NUM_OBSERVACIONES)

    # Generar Timestamp aleatorio entre Mayo 2025 y Mayo 2026
    start_date = pd.to_datetime('2025-05-01')
    end_date = pd.to_datetime('2026-05-12')
    delta_days = (end_date - start_date).days
    
    random_days = np.random.randint(0, delta_days, size=NUM_OBSERVACIONES)
    random_seconds = np.random.randint(0, 86400, size=NUM_OBSERVACIONES)
    
    call_dates = start_date + pd.to_timedelta(random_days, unit='d') + pd.to_timedelta(random_seconds, unit='s')

    # Ensamblar el DataFrame final del CRM
    df_sf = pd.DataFrame({
        'CIF_NO': crm_cif_ids,
        'CALL_TS': call_dates,
        'ACC_STAT': crm_estados,
        'TXT_FLD_99': crm_textos
    })

    # TRAMPA FINAL: Desordenar las filas aleatoriamente. 
    # Esto obliga al desarrollador (IC) a hacer un `.sort_values()` consciente por fecha.
    # Si asume que la última fila es la más reciente por defecto, se equivocará.
    df_sf = df_sf.sample(frac=1).reset_index(drop=True)

    df_sf.to_csv('SF_ACC_NOTES.csv', index=False)
    print("✅ Archivo 'SF_ACC_NOTES.csv' generado exitosamente.")
    print("\n🚀 Todos los datos del simulador están listos para ser cargados en Databricks.")

    spark_df_creditos = spark.createDataFrame(df_kdw)
    spark_df_creditos.write.mode("overwrite").saveAsTable("default.KDW_LN_MASTER")

    spark_df_crm = spark.createDataFrame(df_sf)
    spark_df_crm.write.mode("overwrite").saveAsTable("default.SF_ACC_NOTES")

if __name__ == "__main__":
    generar_datos_simulador()