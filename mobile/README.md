# Chaski: app móvil (React Native + Expo)

## Instalar

Necesitas Node.js 22 LTS. En el celular instala la app **Expo Go** (Play Store o App Store).

```bash
cd mobile
npm install
```

## Ejecutar

```bash
npm start        # muestra un QR: escanéalo con Expo Go (Android) o con la cámara (iPhone)
npm run web      # abre la app en el navegador
npm run android  # abre el emulador de Android, si tienes Android Studio
```

El celular y la compu deben estar en la misma red Wi-Fi. Si la red de la U bloquea la conexión, usa `npx expo start --tunnel`.

## Conexión con el backend

La app necesita la API corriendo en la misma compu:

```bash
cd backend
uvicorn app.main:app --reload --host 0.0.0.0
```

La app usa sola la IP de la compu que muestra el QR, en el puerto 8000. Si usas `--tunnel` o la API
está en otro lado, copia `.env.example` como `.env`, escribe ahí `EXPO_PUBLIC_API_URL` y reinicia
Expo.

El código de verificación aparece en la consola de uvicorn, porque todavía no se envían correos.

## Mapa

En Expo Go el mapa funciona sin configurar nada. Para el APK (sprint 5) hará falta una clave de
Google Maps para Android. En el navegador se muestra una lista, porque `react-native-maps` solo
funciona en el celular.

Si el mapa sale vacío, carga los datos de prueba: `python -m scripts.seed_reportes` en `backend/`.

## Estructura

```
mobile/
├── app.json          # nombre, ícono y paquete de la app
├── assets/           # íconos e imágenes
└── src/
    ├── app/          # pantallas: cada archivo es una ruta (Expo Router)
    ├── components/   # piezas reutilizables (campos, botones, encabezados)
    ├── services/     # cliente HTTP de la API, sesión y almacén cifrado
    ├── models/       # tipos y validaciones
    └── theme.ts      # colores y fuentes de la línea gráfica
```

## Comprobar antes de un pull request

```bash
npm run typecheck   # errores de TypeScript
npm test            # pruebas con Jest
```
