# Procesador de Facturas PDF

Este proyecto contiene un script de Python para automatizar el procesamiento de facturas en formato PDF. El script extrae información relevante de cada factura, como el Código Único de Factura Electrónica (CUFE), y la almacena en una base de datos SQLite para su fácil consulta y gestión.

## Requisitos

- Python 3.6 o superior.
- Las librerías de Python especificadas en el archivo `requirements.txt`.

## Instalación

1.  Clona o descarga este repositorio en tu máquina local.
2.  Abre una terminal o línea de comandos y navega hasta el directorio del proyecto.
3.  Instala las dependencias necesarias ejecutando el siguiente comando:

    ```bash
    pip install -r requirements.txt
    ```

## Uso

1.  Coloca todos los archivos de facturas en formato `.pdf` dentro de la carpeta `Files/`. Si la carpeta no existe, créala en el mismo directorio que el script.
2.  Ejecuta el script desde la terminal con el siguiente comando:

    ```bash
    python scriptFacturas.py
    ```

3.  El script procesará cada archivo PDF, extraerá la información y la guardará en la base de datos `facturas.db`. Se mostrará en la consola el progreso del procesamiento para cada archivo.

## Estructura del Proyecto

```
.
├── Files/
│   ├── factura1.pdf
│   └── factura2.pdf
├── facturas.db
├── scriptFacturas.py
├── requirements.txt
└── README.md
```

-   **`Files/`**: Directorio donde se deben colocar las facturas en formato PDF para ser procesadas.
-   **`facturas.db`**: Base de datos SQLite que se crea o actualiza para almacenar la información extraída de las facturas.
-   **`scriptFacturas.py`**: El script principal de Python que orquesta todo el proceso.
-   **`requirements.txt`**: Archivo que lista las dependencias de Python del proyecto.
-   **`README.md`**: Este archivo.
