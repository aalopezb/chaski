# Mapa de bounded contexts

Chaski se divide en cuatro contextos. Cada uno es una carpeta dentro de `backend/app/` con sus capas
`domain`, `application`, `infrastructure` y `api`. Un contexto no importa clases del dominio de otro:
solo comparte identificadores (por ejemplo, el `id` del estudiante).

```mermaid
flowchart LR
    I[Identidad<br/>registro, verificación, sesión]
    R[Reportes<br/>reportes y mapa colaborativo]
    P[Pertenencias<br/>rastreadores, ubicaciones, geocercas]
    S[Suscripciones<br/>plan gratis y Premium]
    IA[[IA de voz<br/>faster-whisper + Claude]]
    IOT[[Rastreador ESP32<br/>MQTT]]

    I -- "id del estudiante (JWT)" --> R
    I -- "id del estudiante (JWT)" --> P
    I -- "id del estudiante" --> S
    S -- "¿es Premium?" --> P
    IA -- "categoría sugerida" --> R
    IOT -- "ubicaciones por MQTT" --> P
```

## Identidad (núcleo de soporte)

- Responsable: Abel y Sebastian.
- Qué hace: registro verificado con correo `@uce.edu.ec` y código dactilar, verificación por correo e inicio de sesión con JWT.
- Expone: el token JWT con el `id` del estudiante, que usan los demás contextos.

## Reportes (núcleo del negocio)

- Responsable: Xavier (dominio) y Abel (casos de uso y API).
- Qué hace: crear reportes en una coordenada, clasificarlos en cuatro colores y consultar los cercanos con PostGIS.
- Depende de: Identidad (quién reporta) y del adaptador de IA para el reporte por voz.

## Pertenencias (núcleo del negocio, Premium)

- Responsable: Xavier.
- Qué hace: recibir ubicaciones de rastreadores por MQTT, guardarlas en PostGIS y avisar cuando una pertenencia sale de su geocerca.
- Depende de: Identidad (dueño) y Suscripciones (solo Premium).

## Suscripciones (genérico)

- Responsable: Abel.
- Qué hace: plan gratis o Premium con pago simulado.

## Relación entre contextos

| Aguas arriba | Aguas abajo | Tipo de relación |
|---|---|---|
| Identidad | Reportes, Pertenencias, Suscripciones | Open Host Service (token JWT) |
| Suscripciones | Pertenencias | Cliente-proveedor |
| IA de voz (servicio externo) | Reportes | Capa anticorrupción (puerto `ClasificadorDeIncidentes`) |
| Rastreador (dispositivo) | Pertenencias | Capa anticorrupción (suscriptor MQTT) |
