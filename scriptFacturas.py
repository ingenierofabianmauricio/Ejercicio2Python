#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
import sqlite3
import sys

try:
    import pypdf
except ImportError:
    print("La librería 'pypdf' no está instalada.")
    print("Instálala con: pip install pypdf")
    sys.exit(1)

# Regex: 95–100 caracteres hex, permitiendo espacios/saltos de línea entre medias
REGEX_CUFE = re.compile(r'(?:[0-9a-fA-F]\s*){95,100}', re.IGNORECASE)


def extraer_cufe(texto):
    """Devuelve el CUFE limpio (sin espacios) o None si no lo encuentra."""
    m = REGEX_CUFE.search(texto)
    if not m:
        return None
    return re.sub(r'\s+', '', m.group(0))


def main():
    # Crear / abrir base de datos y tabla
    conn = sqlite3.connect("facturas.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS facturas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre_archivo TEXT NOT NULL,
            numero_paginas INTEGER NOT NULL,
            cufe TEXT,
            peso_archivo REAL NOT NULL
        )
    """)
    conn.commit()

    directorio = "files"

    if not os.path.isdir(directorio):
        print(f"El directorio '{directorio}' no existe.")
        conn.close()
        return

    for nombre in os.listdir(directorio):
        if not nombre.lower().endswith(".pdf"):
            continue

        ruta = os.path.join(directorio, nombre)

        try:
            with open(ruta, "rb") as f:
                lector = pypdf.PdfReader(f)
                texto = ""
                for pagina in lector.pages:
                    texto += pagina.extract_text() or ""
                num_paginas = len(lector.pages)
        except Exception as e:
            print(f"Error leyendo {ruta}: {e}")
            continue

        cufe = extraer_cufe(texto)
        peso_kb = os.path.getsize(ruta) / 1024.0

        cursor.execute(
            "INSERT INTO facturas (nombre_archivo, numero_paginas, cufe, peso_archivo) VALUES (?, ?, ?, ?)",
            (nombre, num_paginas, cufe, peso_kb),
        )

        print(
            f"Procesado: {nombre} | Páginas: {num_paginas} | "
            f"CUFE: {cufe or 'NO ENCONTRADO'} | Peso: {peso_kb:.2f} KB"
        )

    conn.commit()
    conn.close()
    print("\nProceso completado. Datos guardados en 'facturas.db'.")


if __name__ == "__main__":
    main()
