#!/usr/bin/env python3
"""
Run this script whenever you update patna_centers.xlsx
It converts the spreadsheet to resources.json for the app.

Usage:
  python3 scripts/export_json.py
"""
import pandas as pd
import json
import os

SRC  = os.path.join(os.path.dirname(__file__), '..', 'data', 'patna_centers.xlsx')
DEST = os.path.join(os.path.dirname(__file__), '..', 'data', 'resources.json')

df = pd.read_excel(SRC, header=None)
df.columns = ['name', 'type', 'locality', 'address', 'lat', 'lon', 'phone']
df = df[df['type'] != 'type']
df['phone'] = df['phone'].fillna('').astype(str).str.strip()
df['phone'] = df['phone'].replace('nan', '')
df['lat']   = pd.to_numeric(df['lat'], errors='coerce')
df['lon']   = pd.to_numeric(df['lon'], errors='coerce')
df = df.dropna(subset=['lat', 'lon'])
df = df.drop_duplicates(subset=['name', 'lat', 'lon'])
records = df.to_dict('records')

with open(DEST, 'w', encoding='utf-8') as f:
    json.dump(records, f, separators=(',', ':'), ensure_ascii=False)

print(f"✓  Exported {len(records)} resources → data/resources.json")
