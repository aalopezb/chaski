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

## Estructura

```
mobile/
├── app.json          # nombre, ícono y paquete de la app
├── assets/           # íconos e imágenes
└── src/
    ├── app/          # pantallas: cada archivo es una ruta (Expo Router)
    ├── components/   # piezas reutilizables (campos, botones, encabezados)
    ├── services/     # cliente HTTP de la API (sprint 2)
    ├── models/       # tipos y validaciones
    └── theme.ts      # colores y fuentes de la línea gráfica
```

## Comprobar antes de un pull request

```bash
npm run typecheck   # errores de TypeScript
npm test            # pruebas con Jest
```
