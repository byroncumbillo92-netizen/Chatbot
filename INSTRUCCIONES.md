# Bot Instagram – Guía de instalación

## Cuentas que necesitas (todas gratis)
- Instagram de Negocio o Creador
- render.com (servidor gratis)
- developers.facebook.com (API gratis)

---

## Paso 1 – Sube el código a GitHub
1. Crea cuenta en github.com
2. Crea repositorio nuevo
3. Sube los 3 archivos: main.py, requirements.txt, INSTRUCCIONES.md

## Paso 2 – Despliega en Render.com
1. render.com → New → Web Service
2. Conecta tu repositorio de GitHub
3. Configuración:
   - Runtime: Python 3
   - Build command: pip install -r requirements.txt
   - Start command: gunicorn main:app
4. Guarda la URL que te dan: https://tu-bot.onrender.com

## Paso 3 – Crea tu App en Meta
1. developers.facebook.com → Mis Apps → Crear app
2. Tipo: Business
3. Añade producto: Instagram Graph API
4. Ve a Webhooks y configura:
   - URL de callback: https://tu-bot.onrender.com/webhook
   - Token de verificación: la palabra que elijas (ej: fitness2024)
   - Campos: comments

## Paso 4 – Variables de entorno en Render
Ve a tu servicio en Render → Environment → Add Variable:

  VERIFY_TOKEN = fitness2024  (la misma del paso 3)
  ACCESS_TOKEN = (token de Graph API Explorer en Meta)
  APP_SECRET   = (App Secret en configuración de tu app de Meta)

## Paso 5 – Prueba
1. Publica un Reel
2. Comenta "GUIA" desde otra cuenta
3. En segundos recibes el DM

---

## Para cambiar la palabra clave o el mensaje
Edita main.py:
  KEYWORD = "GUIA"         <- cambia la palabra
  DM_MESSAGE = """..."""   <- cambia el mensaje
