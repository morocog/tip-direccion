#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Motor de Conversión y Compilación ETL para TIP México.
Transforma los reportes de llamadas de conmutador cloud al layout oficial de operaciones
(layout_data_repli.xlsx) requerido por Laura Mercado (TIP México).

Uso:
    python convertir_layout_tip.py [--inputs FILE1 FILE2 ...] [--template TEMPLATE.xlsx] [--output OUTPUT.xlsx] [--semana 1|2]
"""

import os
import sys
import argparse
import datetime
from pathlib import Path
from copy import copy
import pandas as pd
import openpyxl

# Blindaje de codificación en consola Windows
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# Umbral contractual de Nivel de Servicio (SLA) en segundos (ASA <= 20s)
SLA_THRESHOLD_SECONDS = 20

# Mapeo oficial canónico homologado: Colas de conmutador y desvíos PBX a Cuentas de Flota TIP México
# Catálogo oficial:
# 8001 / 9001 -> tip_general ([TIP General] | 800 908 6700)
# 8002 / 9002 -> tip_bitcar  ([Bitcar]      | 800 999 2136)
# 8003 / 9003 -> tip_ofs     ([OFS]         | 55 5093 7300)
# 8004 / 9004 -> tip_jac     ([JAC]         | 800 649 0751)
# 8005 / 9005 -> tip_kia     ([KIA]         | 800 999 1151)
# 8006 / 9006 -> tip_mg      ([MG]          | 800 999 2057)
# 8007 / 9007 -> tip_gco     ([GCO]         | 800 967 0527)
# 8008 / 9008 -> tip_chirey  ([Chirey]      | 800 649 0084)
# 8009 / 9009 -> tip_carnot  ([Carnot]      | 800 122 7668)
QUEUE_MAPPING = {
    # Series 8000 (Colas de conmutador cloud)
    "8001": "tip_general",
    "8002": "tip_bitcar",
    "8003": "tip_ofs",
    "8004": "tip_jac",
    "8005": "tip_kia",
    "8006": "tip_mg",
    "8007": "tip_gco",
    "8008": "tip_chirey",
    "8009": "tip_carnot",
    # Series 9000 (Desvíos PBX homologados)
    "9001": "tip_general",
    "9002": "tip_bitcar",
    "9003": "tip_ofs",
    "9004": "tip_jac",
    "9005": "tip_kia",
    "9006": "tip_mg",
    "9007": "tip_gco",
    "9008": "tip_chirey",
    "9009": "tip_carnot",
    # Mapeos directos por nombre o CallerID Prefix
    "tip_general": "tip_general",
    "tip_bitcar": "tip_bitcar",
    "tip_ofs": "tip_ofs",
    "tip_jac": "tip_jac",
    "tip_kia": "tip_kia",
    "tip_mg": "tip_mg",
    "tip_gco": "tip_gco",
    "tip_chirey": "tip_chirey",
    "tip_carnot": "tip_carnot",
    "[tip general]": "tip_general",
    "[bitcar]": "tip_bitcar",
    "[ofs]": "tip_ofs",
    "[jac]": "tip_jac",
    "[kia]": "tip_kia",
    "[mg]": "tip_mg",
    "[gco]": "tip_gco",
    "[chirey]": "tip_chirey",
    "[carnot]": "tip_carnot"
}

def normalize_queue_key(raw_val):
    """Normaliza el identificador de cola eliminando espacios, decimales y pasando a minúsculas."""
    if raw_val is None or pd.isna(raw_val):
        return ""
    s = str(raw_val).strip()
    if s.endswith(".0"):
        s = s[:-2]
    return s.lower()

def resolve_campaign(raw_queue):
    """Resuelve el nombre canónico de la campaña con salvaguarda y aviso en log ante colas desconocidas."""
    key = normalize_queue_key(raw_queue)
    if key in QUEUE_MAPPING:
        return QUEUE_MAPPING[key]
    print(f"[ADVERTENCIA] Cola no catalogada detectada: '{raw_queue}'. Se asigna 'tip_cola_{key}'.")
    return f"tip_cola_{key}"

def parse_call_record(row, schema_type):
    """Normaliza un registro de llamada según el esquema del archivo."""
    try:
        if schema_type == 'schema_a':
            raw_fecha = row['entrada_cola']
            if isinstance(raw_fecha, (datetime.datetime, pd.Timestamp)):
                dt = raw_fecha.to_pydatetime() if hasattr(raw_fecha, 'to_pydatetime') else raw_fecha
            else:
                raw_str = str(raw_fecha).strip()
                try:
                    dt = datetime.datetime.strptime(raw_str, '%d/%m/%Y %H:%M')
                except ValueError:
                    try:
                        dt = datetime.datetime.strptime(raw_str, '%Y-%m-%d %H:%M:%S')
                    except ValueError:
                        dt = pd.to_datetime(raw_str).to_pydatetime()
                    
            cola = normalize_queue_key(row['cola'])
            espera = float(row['espera_seg']) if pd.notnull(row['espera_seg']) else 0.0
            conversacion = float(row['conversacion_seg']) if pd.notnull(row['conversacion_seg']) else 0.0
            resultado = str(row['resultado']).strip().upper()
            
            is_aten = (resultado == 'CONTESTADA')
            is_ab_raw = (resultado == 'ABANDONADA')
            is_corta = is_ab_raw and (espera <= 10.0)
            is_ab = is_ab_raw and not is_corta
            is_canc = (resultado == 'NO_CONTESTADA') or (not is_aten and not is_ab_raw)
            numero = str(row.get('numero_origen', '')).strip()
            
            return {
                'fecha': dt.date(),
                'hora': dt.hour,
                'fin_ts': dt,
                'cola': cola,
                'espera': espera,
                'conversacion': conversacion,
                'is_aten': is_aten,
                'is_ab': is_ab,
                'is_corta': is_corta,
                'is_canc': is_canc,
                'numero': numero
            }
            
        elif schema_type == 'schema_b':
            raw_fin = row['Fin']
            if isinstance(raw_fin, (datetime.datetime, pd.Timestamp)):
                dt_fin = raw_fin.to_pydatetime() if hasattr(raw_fin, 'to_pydatetime') else raw_fin
            else:
                raw_str = str(raw_fin).strip()
                try:
                    dt_fin = datetime.datetime.strptime(raw_str, '%Y-%m-%d %H:%M:%S')
                except ValueError:
                    dt_fin = pd.to_datetime(raw_str).to_pydatetime()
                
            cola = normalize_queue_key(row['Cola'])
            espera = float(row['Espera (s)']) if pd.notnull(row['Espera (s)']) else 0.0
            conversacion = float(row['Conversación (s)']) if pd.notnull(row['Conversación (s)']) else 0.0
            
            dt_start = dt_fin - datetime.timedelta(seconds=(espera + conversacion))
            
            cat = str(row.get('Categoría', '')).strip().upper()
            if not cat:
                for k in row.keys():
                    if 'categor' in str(k).lower():
                        cat = str(row[k]).strip().upper()
                        break
            res = str(row.get('Resultado', '')).strip().upper()
            numero = str(row.get('Número', '')).strip()
            
            is_aten = (cat == 'CONTESTADA' or res == 'FINALIZADA')
            is_ab_raw = (cat == 'ABANDONADA' or res == 'ABANDONADA')
            is_canc = (cat == 'NO_CONTESTADA' or res == 'NO_CONTESTADA')
            if not is_aten and not is_ab_raw and not is_canc:
                is_ab_raw = True
            is_corta = is_ab_raw and (espera <= 10.0)
            is_ab = is_ab_raw and not is_corta
            
            return {
                'fecha': dt_start.date(),
                'hora': dt_start.hour,
                'fin_ts': dt_fin,
                'cola': cola,
                'espera': espera,
                'conversacion': conversacion,
                'is_aten': is_aten,
                'is_ab': is_ab,
                'is_corta': is_corta,
                'is_canc': is_canc,
                'numero': numero
            }
    except Exception as e:
        return None

def detect_schema(file_path):
    """Detecta el esquema del archivo CSV o XLSX de forma tolerante a codificación y BOM."""
    if file_path.lower().endswith('.xlsx'):
        df_sample = pd.read_excel(file_path, nrows=3)
    else:
        df_sample = pd.read_csv(file_path, nrows=3, encoding='utf-8-sig')
    cols = [str(c).strip() for c in df_sample.columns]
    if 'entrada_cola' in cols:
        return 'schema_a'
    elif 'Fin' in cols and 'Cola' in cols:
        return 'schema_b'
    else:
        raise ValueError(f"Esquema no reconocido para {file_path}. Columnas: {cols}")

def load_all_calls(file_paths, start_date=None, end_date=None):
    """Carga y consolida llamadas con deduplicación por firma única y filtro de fechas opcional."""
    calls = []
    seen = set()
    for path in file_paths:
        if not os.path.exists(path):
            print(f"[ADVERTENCIA] Archivo no encontrado: {path}")
            continue
        schema = detect_schema(path)
        print(f"[INFO] Procesando {os.path.basename(path)} con esquema '{schema}'...")
        if path.lower().endswith('.xlsx'):
            df = pd.read_excel(path)
        else:
            df = pd.read_csv(path, encoding='utf-8-sig')
            
        for _, row in df.iterrows():
            rec = parse_call_record(row, schema)
            if rec:
                if start_date and rec['fecha'] < start_date:
                    continue
                if end_date and rec['fecha'] > end_date:
                    continue
                    
                sig = (rec['fecha'], rec['fin_ts'], rec['cola'], rec['espera'], rec['conversacion'], rec.get('numero', ''), rec['is_aten'])
                if sig in seen:
                    continue
                seen.add(sig)
                calls.append(rec)
                
    print(f"[OK] Total de llamadas válidas únicas importadas: {len(calls)}")
    return calls

def aggregate_by_interval(calls):
    """Agrupa llamadas por (fecha, franja horaria, campaña) y calcula métricas."""
    groups = {}
    for c in calls:
        fecha = c['fecha']
        hora = c['hora']
        franja = f"{hora:02d}:00 - {hora+1:02d}:00"
        campana = resolve_campaign(c['cola'])
        
        key = (fecha, franja, campana)
        if key not in groups:
            groups[key] = []
        groups[key].append(c)
        
    aggregated = []
    for key in sorted(groups.keys()):
        fecha, franja, campana = key
        c_list = groups[key]
        
        total = len(c_list)
        aten_list = [c for c in c_list if c['is_aten']]
        ab_list = [c for c in c_list if c['is_ab']]
        corta_list = [c for c in c_list if c.get('is_corta', False)]
        canc_list = [c for c in c_list if c.get('is_canc', False)]
        
        aten = len(aten_list)
        ab = len(ab_list)
        corta = len(corta_list)
        canc = len(canc_list)
        acd = total
        fuera_hora = 0
        canc_vm = 0
        
        aten_sl_plus = len([c for c in aten_list if c['espera'] <= SLA_THRESHOLD_SECONDS])
        aten_sl_minus = aten - aten_sl_plus
        ab_sl_plus = len([c for c in ab_list if c['espera'] <= SLA_THRESHOLD_SECONDS])
        ab_sl_minus = ab - ab_sl_plus
        canc_sl_plus = len([c for c in canc_list if c['espera'] <= SLA_THRESHOLD_SECONDS])
        canc_sl_minus = canc - canc_sl_plus
        
        sl_pct = (aten_sl_plus / total) if total > 0 else 1.0
        pct_aten = (aten / total) if total > 0 else 0.0
        pct_ab = (ab / total) if total > 0 else 0.0
        fuera_hora_pct = 0.0
        
        dur_tot_s = sum(c['espera'] + c['conversacion'] for c in c_list)
        aten_tot_s = sum(c['conversacion'] for c in aten_list)
        esp_tot_s = sum(c['espera'] for c in c_list)
        resp_tot_s = sum(c['espera'] for c in aten_list)
        ab_tot_s = sum(c['espera'] for c in ab_list)
        
        asa_s = (resp_tot_s / aten) if aten > 0 else 0.0
        prom_dur_s = (dur_tot_s / total) if total > 0 else 0.0
        prom_esp_s = (esp_tot_s / total) if total > 0 else 0.0
        prom_resp_s = (resp_tot_s / aten) if aten > 0 else 0.0
        prom_aten_s = (aten_tot_s / aten) if aten > 0 else 0.0
        prom_ab_s = (ab_tot_s / ab) if ab > 0 else 0.0
        
        max_dur_s = max([c['espera'] + c['conversacion'] for c in c_list], default=0.0)
        max_resp_s = max([c['espera'] for c in aten_list], default=0.0)
        max_timb_s = max([c['espera'] for c in c_list], default=0.0)
        max_aten_s = max([c['conversacion'] for c in aten_list], default=0.0)
        
        def to_excel_time(seconds):
            return seconds / 86400.0
            
        row_dict = {
            1: fecha,                                    # Corte
            2: franja,                                   # franja
            3: campana,                                  # Campaña
            4: total,                                    # Total
            5: None,                                     # Tot. Web
            6: fuera_hora,                               # Fuera Hora
            7: aten,                                     # Aten.
            8: ab,                                       # Ab.
            9: canc,                                     # Canc.
            10: canc_vm,                                 # Canc. VM
            11: None,                                    # Espera Virtual
            12: acd,                                     # ACD
            13: 0,                                       # IVR
            14: 0,                                       # Pura IVR
            15: 0,                                       # Fuera Hora S/ IVR
            16: corta,                                   # Corta (Abandono <= 10s)
            17: 0,                                       # Larga
            18: 0,                                       # Fant.
            19: 0,                                       # Atend. C/ Agenda
            20: 0,                                       # Ab. C/ Agenda
            21: sl_pct,                                  # % SL
            22: fuera_hora_pct,                          # Fuera Hora %
            23: pct_aten,                                # % atención
            24: pct_ab,                                  # % Ab.
            25: to_excel_time(asa_s),                    # ASA
            26: 0,                                       # LPH
            27: 0,                                       # GPH
            28: to_excel_time(dur_tot_s),                # Tiempo Dur.
            29: 0.0,                                     # Tiempo fuera hora
            30: 0.0,                                     # Tiempo IVR
            31: to_excel_time(esp_tot_s),                # Tiempo Esp.
            32: to_excel_time(resp_tot_s),               # Tiempo Resp.
            33: 0.0,                                     # Tiempo ACD
            34: to_excel_time(esp_tot_s),                # Tiempo Timb.
            35: to_excel_time(aten_tot_s),               # Tiempo atención
            36: 0.0,                                     # Tiempo Conc.
            37: to_excel_time(ab_tot_s),                 # Tiempo Ab.
            38: 0.0,                                     # Tiempo Fant.
            39: 0.0,                                     # Tiempo Ret.
            40: 0.0,                                     # Tiempo Tr.
            41: 0.0,                                     # Tiempo Conf.
            42: to_excel_time(prom_dur_s),               # Promedio tiempo Dur.
            43: 0.0,                                     # Promedio tiempo fuera hora
            44: to_excel_time(prom_esp_s),               # Promedio tiempo espera
            45: to_excel_time(prom_resp_s),              # Promedio tiempo respuesta
            46: 0.0,                                     # Promedio tiempo ACD
            47: to_excel_time(prom_esp_s),               # Promedio tiempo Timb.
            48: to_excel_time(prom_aten_s),              # Promedio tiempo atención
            49: 0.0,                                     # Promedio tiempo Conc.
            50: to_excel_time(prom_ab_s),                # Promedio tiempo Ab.
            51: 0.0,                                     # Promedio tiempo Ret.
            52: to_excel_time(max_dur_s),                # Máx tiempo Dur.
            53: 0.0,                                     # Máx tiempo IVR
            54: to_excel_time(max_resp_s),               # Máx tiempo respuesta
            55: to_excel_time(max_timb_s),               # Máx tiempo Timb.
            56: to_excel_time(max_aten_s),               # Máx. tiempo atención
            57: 0.0,                                     # Máx tiempo Conc.
            58: 0.0,                                     # Máx tiempo Ret.
            59: aten_sl_plus,                            # Aten. SL+
            60: ab_sl_plus,                              # Ab. SL+
            61: canc_sl_plus,                            # Canc. SL+
            62: aten_sl_minus,                           # Aten. SL-
            63: ab_sl_minus,                             # Ab. SL-
            64: canc_sl_minus,                           # Canc. SL-
            65: 0.0,                                     # % Busy Ag.
            66: 0.0,                                     # % Att. Ag.
            67: 0.0,                                     # Tiempo Log.
            68: 0.0,                                     # Tiempo Act.
            69: 0.0,                                     # Tiempo Agtes
            70: 0,                                       # Ag./h
            71: 0,                                       # C/ Ret.
            72: 0,                                       # Promedio C/ Ret.
            73: 0,                                       # C/ Conf.
            74: 0,                                       # Promedio C/ Conf.
            75: 0,                                       # Tr.
            76: 0,                                       # Tr. Ag.
            77: 0,                                       # Tr. Camp.
            78: 0,                                       # Tr. Cola
            79: 0,                                       # Tr. Num.
            80: 0,                                       # Promedio Tr.
            81: 0,                                       # Avg Tr. Ag.
            82: 0,                                       # Pro. Tr. Camp.
            83: 0,                                       # Promedio Tr. Cola
            84: 0,                                       # Promedio Tr. Num.
            85: None                                     # Máx agentes Logueados
        }
        aggregated.append(row_dict)
        
    return aggregated

def generate_excel(aggregated_data, template_path, output_path):
    """Carga plantilla oficial y escribe los datos agregados conservando estilos."""
    print(f"[INFO] Cargando plantilla Excel: {template_path}")
    wb = openpyxl.load_workbook(template_path)
    ws = wb.active
    
    sample_styles = []
    for col_idx in range(1, 86):
        c = ws.cell(2, col_idx)
        sample_styles.append({
            'font': copy(c.font),
            'border': copy(c.border),
            'fill': copy(c.fill),
            'number_format': c.number_format,
            'alignment': copy(c.alignment)
        })
        
    max_row = ws.max_row
    if max_row >= 2:
        ws.delete_rows(2, max_row - 1)
        
    print(f"[INFO] Escribiendo {len(aggregated_data)} registros agregados en el layout...")
    for row_num, row_data in enumerate(aggregated_data, start=2):
        for col_idx in range(1, 86):
            val = row_data.get(col_idx, None)
            cell = ws.cell(row=row_num, column=col_idx, value=val)
            
            st = sample_styles[col_idx - 1]
            if st['font']: cell.font = st['font']
            if st['border']: cell.border = st['border']
            if st['fill']: cell.fill = st['fill']
            if st['number_format']: cell.number_format = st['number_format']
            if st['alignment']: cell.alignment = st['alignment']
            
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    wb.save(output_path)
    print(f"[EXITO] Archivo generado correctamente en: {output_path}")

def main():
    repo_root = Path(__file__).resolve().parent.parent
    default_template = repo_root / "reportes" / "plantilla" / "layout_data_repli.xlsx"

    parser = argparse.ArgumentParser(description="Conversor ETL de llamadas a Layout Oficial de Operaciones TIP México")
    parser.add_argument('--semana', choices=['1', '2', '3', '4'], help="Selección rápida de semana (1, 2, 3 o 4) usando archivos del repositorio")
    parser.add_argument('--inputs', nargs='*', help="Rutas a los archivos CSV/XLSX de llamadas")
    parser.add_argument('--template', help="Ruta al archivo plantilla layout_data_repli.xlsx")
    parser.add_argument('--output', help="Ruta de destino para el archivo compilado")
    parser.add_argument('--start-date', help="Fecha de inicio (YYYY-MM-DD), ej. 2026-10-19")
    parser.add_argument('--end-date', help="Fecha de fin (YYYY-MM-DD), ej. 2026-10-23")
    
    args = parser.parse_args()
    
    # 1. Resolución de archivos de entrada y fechas según parámetros
    if args.semana == '1':
        s1_dir = repo_root / "reportes" / "Semana-01_19-al-23-Oct-2026"
        f_norm = s1_dir / "soporte_origen" / "llamadas_19_al_21_oct.xlsx"
        f_orig = s1_dir / "soporte_origen" / "Llamdas 19-21 oct TIP.xlsx"
        f_19_21 = str(f_norm if f_norm.exists() else f_orig)
        csv_files = [
            f_19_21,
            str(s1_dir / "soporte_origen" / "llamadas_22_al_27_oct.csv")
        ]
        start_d = datetime.date(2026, 10, 19)
        end_d = datetime.date(2026, 10, 23)
        default_out = s1_dir / "entregables" / "layout_data_repli_19_al_23_oct_2026.xlsx"
    elif args.semana == '2':
        s2_dir = repo_root / "reportes" / "Semana-02_26-al-30-Oct-2026"
        csv_files = [
            str(s2_dir / "soporte_origen" / "llamadas.csv")
        ]
        start_d = datetime.date(2026, 10, 26)
        end_d = datetime.date(2026, 10, 30)
        default_out = s2_dir / "entregables" / "layout_data_repli_26_al_30_oct_2026.xlsx"
    elif args.semana == '3':
        s3_dir = repo_root / "reportes" / "Semana-03_02-al-06-Nov-2026"
        csv_files = [
            str(s3_dir / "soporte_origen" / "llamadas.csv")
        ]
        start_d = datetime.date(2026, 11, 2)
        end_d = datetime.date(2026, 11, 6)
        default_out = s3_dir / "entregables" / "layout_data_repli_02_al_06_nov_2026.xlsx"
    elif args.semana == '4':
        s4_dir = repo_root / "reportes" / "Semana-04_09-al-13-Nov-2026"
        csv_files = [
            str(s4_dir / "soporte_origen" / "llamadas.csv")
        ]
        start_d = datetime.date(2026, 11, 9)
        end_d = datetime.date(2026, 11, 13)
        default_out = s4_dir / "entregables" / "layout_data_repli_09_al_13_nov_2026.xlsx"
    elif args.inputs:
        csv_files = args.inputs
        start_d = datetime.date.fromisoformat(args.start_date) if args.start_date else None
        end_d = datetime.date.fromisoformat(args.end_date) if args.end_date else None
        default_out = Path(args.output) if args.output else repo_root / "reportes" / "layout_data_repli_compilado.xlsx"
    else:
        # Modo por omisión (Semana 4 más reciente en el repositorio)
        print("[INFO] No se especificaron entradas ni semana. Usando Semana 4 del repositorio...")
        s4_dir = repo_root / "reportes" / "Semana-04_09-al-13-Nov-2026"
        csv_files = [str(s4_dir / "soporte_origen" / "llamadas.csv")]
        start_d = datetime.date(2026, 11, 9)
        end_d = datetime.date(2026, 11, 13)
        default_out = s4_dir / "entregables" / "layout_data_repli_09_al_13_nov_2026.xlsx"
        
    template_file = args.template or str(default_template)
    if not os.path.exists(template_file):
        fallback_tmpl = os.path.expanduser(r"~\Downloads\layout_data_repli.xlsx")
        if os.path.exists(fallback_tmpl):
            template_file = fallback_tmpl
        else:
            print(f"[ERROR] No se encontró la plantilla en: {template_file}")
            sys.exit(1)
            
    output_file = args.output or str(default_out)
    
    if start_d and end_d:
        print(f"[INFO] Compilando rango semanal: {start_d} al {end_d}")
    else:
        print("[INFO] Compilando todos los registros presentes en las fuentes sin filtro de fechas.")
        
    calls = load_all_calls(csv_files, start_date=start_d, end_date=end_d)
    if not calls:
        print("[ERROR] No se recuperaron llamadas válidas para procesar.")
        sys.exit(1)
        
    aggregated = aggregate_by_interval(calls)
    print(f"[OK] Se generaron {len(aggregated)} franjas horarias x campaña.")
    generate_excel(aggregated, template_file, output_file)

if __name__ == "__main__":
    main()
