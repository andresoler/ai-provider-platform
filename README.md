# Plataforma de Gestión de Proveedores con IA (B2B AI Platform)

Este proyecto es una recreación arquitectónica de un sistema B2B transaccional real, diseñado para el **onboarding y validación automatizada de proveedores** mediante el uso de Inteligencia Artificial y pipelines de extracción de datos.

## 🚀 Arquitectura y Tecnologías

El sistema está construido siguiendo estándares de grado empresarial, enfocándose en la modularidad, escalabilidad y tolerancia a fallos.

- **Core Backend:** Django REST Framework (DRF)
- **Base de Datos:** PostgreSQL 15 (vía Docker)
- **Pipeline de Ingesta:** `pytesseract` y `Pillow` para extracción óptica de caracteres (OCR).
- **Motor de Evaluación (IA):** Integración con **AWS Bedrock** (Anthropic Claude 3) usando `boto3`.

---

## 🧠 Diseño del Sistema (Highlights para Ingeniería)

### 1. Ingesta Transaccional y OCR
Cuando un proveedor sube un documento, el sistema no solo almacena el archivo físicamente, sino que ejecuta de inmediato un proceso de extracción de texto.
- **Graceful Degradation (Fallback):** Si el servidor donde se despliega no cuenta con dependencias a nivel de SO (como los binarios de Tesseract) o el archivo está corrupto, la API **no se rompe (evita el HTTP 500)**. En su lugar, el pipeline inyecta un texto de reserva, permitiendo que la orquestación continúe sin afectar la experiencia del cliente final.

### 2. Evaluación Automatizada con AWS Bedrock
Una vez que el documento es procesado, el backend se conecta de forma segura con AWS Bedrock. Se ha diseñado la capa de `AIEvaluator` utilizando el patrón de **Dependency Injection / Mocking**:
- En producción, envía el texto al modelo fundacional Claude para extraer entidades y calificar la validez del documento.
- En desarrollo (o si carece de credenciales locales), el servicio intercepta las excepciones de `boto3` (`NoCredentialsError`) y enruta la evaluación hacia un motor lógico simulado.

### 3. Automatización de Procesos de Negocio
El objetivo final del sistema no es ser un simple CRUD, sino ahorrar tiempo operativo humano. Si el `AIEvaluator` califica la calidad del documento por encima del umbral de aprobación (ej. `> 70/100`), la base de datos promueve el estado del proveedor de `pending` a `validated` de forma instantánea y completamente autónoma.

---

## ⚙️ Guía de Ejecución Local

Para levantar el ecosistema completo en tu máquina local (incluyendo la simulación de IA), sigue estos pasos:

### 1. Levantar Base de Datos (PostgreSQL)
```bash
docker-compose up -d
```

### 2. Preparar el Entorno y Migraciones
```bash
python -m venv venv
.\venv\Scripts\activate   # En Windows
# source venv/bin/activate # En Mac/Linux

pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
```

### 3. Iniciar Servidor API
```bash
python manage.py runserver 8080
```

### 4. Prueba Rápida
1. Accede a `http://localhost:8080/api/vendors/` y crea un proveedor.
2. Navega a `http://localhost:8080/api/documents/`, selecciona tu proveedor, sube una imagen y ejecuta el `POST`.
3. Revisa la respuesta y observarás todo el pipeline en acción: el texto extraído, el puntaje (`ai_quality_score`) generado por el Mock de AWS Bedrock, y la validación automática del proveedor.
