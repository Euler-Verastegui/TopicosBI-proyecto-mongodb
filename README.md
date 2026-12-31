# TopicosBI - Proyecto MongoDB con Python

Proyecto académico de **Tópicos en BI** que demuestra la conexión, operaciones CRUD, consultas avanzadas, índices y agregaciones en **MongoDB** usando **Python (pymongo)**.

## Estructura del proyecto
- `notebook/`: Scripts de conexión, CRUD, consultas avanzadas, índices, agregaciones y el notebook interactivo (`tutorial_mongodb.ipynb`).
- `data/`: Archivo de datos de ejemplo (`sample_data.json`) con documentos para `libros` y `editores`.
- `.env.example`: Plantilla de variables de entorno.
- `requirements.txt`: Dependencias del proyecto.
- `Jenkinsfile`: Pipeline básico de integración continua (CI).

## Pasos rápidos de instalación y uso
1. Crear entorno virtual:
   ```bash
   py -m venv myenv
   ```
2. Activar entorno virtual (Git Bash en Windows):
   ```bash
   source myenv/Scripts/activate
   ```
3. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Configurar credenciales: copiar `.env.example` a `.env` y ajustar la URI de MongoDB (`MONGODB_URI` y `MONGODB_NAME`).
5. Ejecutar scripts de prueba:
   ```bash
   python notebook/connect.py
   python notebook/inserts.py
   ```
   ---

© 2026 Leonard Euler Verástegui De La Cruz.  
Este trabajo está bajo una licencia [Creative Commons Attribution 4.0 Internacional](https://creativecommons.org/licenses/by/4.0/deed.es).