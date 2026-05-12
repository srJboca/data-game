import pandas as pd
import numpy as np

def generar_calidad_mdm_estricta():
    print("Iniciando proceso de Calidad de Datos (Solo limpieza estructural)...")

    # 1. Ingesta de Datos Crípticos
    df_kdw = pd.read_csv('KDW_LN_MASTER.csv')
    df_sf = pd.read_csv('SF_ACC_NOTES.csv')

    # 2. Limpieza de Días de Mora (DPD_CNT)
    # Se corrigen los errores de sistema (nulos y negativos) pero se mantiene el nombre críptico
    df_kdw['DPD_CNT'] = df_kdw['DPD_CNT'].fillna(0).apply(lambda x: 0 if x < 0 else x)

    # 3. Limpieza CRM: LÓGICA DE ÚLTIMA INTERACCIÓN (Ingeniería de Datos)
    # Convertir a formato fecha (datetime)
    df_sf['CALL_TS'] = pd.to_datetime(df_sf['CALL_TS'])
    
    # Ordenar desde la llamada más antigua a la más nueva
    df_sf = df_sf.sort_values(by=['CIF_NO', 'CALL_TS'])
    
    # Eliminar duplicados dejando SOLO la última fila (la llamada más reciente)
    df_sf_latest = df_sf.drop_duplicates(subset=['CIF_NO'], keep='last').copy()

    # 4. Módulo Legal (Regex)
    # Creamos un flag booleano para facilitar el filtro, pero no traducimos el resto
    keywords = ['revoc', 'borrar', 'no autorizo', 'cancelar tratamiento', 'no me vuelvan a contactar']
    df_sf_latest['FLAG_HABEAS_DATA'] = df_sf_latest['TXT_FLD_99'].str.contains('|'.join(keywords), case=False, na=False)

    # 5. Join Final: Ahora es 1 a 1, el monto de la cartera no se duplicará.
    df_master = pd.merge(
        df_kdw,
        df_sf_latest[['CIF_NO', 'ACC_STAT', 'FLAG_HABEAS_DATA', 'CALL_TS']],
        on='CIF_NO'
    )

    # Exportamos el archivo limpio estructuralmente, pero críptico a nivel de negocio
    df_master.to_csv('datos_maestros_limpios.csv', index=False)
    print("✅ Archivo 'datos_maestros_limpios.csv' generado.")
    print("Nota: Las tasas de interés y los nombres de columnas siguen requiriendo el Catálogo.")

    spark_df_crm = spark.createDataFrame(df_master)
    spark_df_crm.write.mode("overwrite").saveAsTable("default.datos_limpios")

if __name__ == "__main__":
    generar_calidad_mdm_estricta()