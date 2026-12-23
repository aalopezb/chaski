# Lenguaje ubicuo de Chaski

Estos son los términos que usamos igual en las conversaciones, en el código y en la app.
Si un término cambia, se cambia aquí primero.

## Identidad

| Término | Significado | En el código |
|---|---|---|
| Estudiante | Miembro de la comunidad UCE con cuenta en Chaski. | `Estudiante` (entidad) |
| Correo institucional | Correo que termina en `@uce.edu.ec`. Es el identificador único del estudiante. | `CorreoInstitucional` (value object) |
| Código dactilar | Los 6 primeros caracteres del código del reverso de la cédula (letra, 4 dígitos, letra; por ejemplo `V4343V`). Se guarda cifrado. | `CodigoDactilar` (value object) |
| Contraseña | Clave de al menos 8 caracteres con letras y números. Se guarda cifrada con argon2. | `Contrasena` (value object) |
| Registro verificado | Alta de un estudiante con correo institucional, código dactilar y contraseña. | `RegistrarEstudiante` (caso de uso) |
| Código de verificación | Número de 6 dígitos que se envía al correo para confirmar que el estudiante es dueño de la cuenta. | `CodigoVerificacion` |
| Estudiante verificado | Estudiante que confirmó su correo. Solo él puede iniciar sesión y reportar. | `Estudiante.verificado` |
| Sesión | Acceso del estudiante a la app, representado por un token JWT. | `IniciarSesion` (caso de uso) |

## Reportes y mapa

| Término | Significado | En el código |
|---|---|---|
| Reporte | Aviso de un estudiante sobre algo que pasa en un punto del mapa. | `Reporte` (entidad) |
| Incidente | Reporte de categoría Rojo. | `Categoria.ROJO` |
| Categoría | Color con el que se clasifica un reporte. Son cuatro: Rojo, Amarillo, Verde y Gris. | `Categoria` (value object) |
| Rojo: Incidentes / Inseguridad | Robos, asaltos, intentos de asalto, acoso, amenazas y peligro inmediato. | `Categoria.ROJO` |
| Amarillo: Precaución | Poca iluminación, congestión vehicular, personas sospechosas, riesgo preventivo. | `Categoria.AMARILLO` |
| Verde: Lugar seguro | Puntos de auxilio, presencia policial, garitas de seguridad, zonas de asistencia. | `Categoria.VERDE` |
| Gris: Otros | Eventos o alertas comunitarias que no encajan en las otras categorías. | `Categoria.GRIS` |
| Coordenada | Latitud y longitud de un punto (WGS 84). | `Coordenada` (value object) |
| Mapa colaborativo | Mapa del campus y sus alrededores (Av. América, La Gasca, Miraflores) con los reportes activos. | pantalla `src/app/(tabs)/inicio.tsx` |
| Reporte por voz | Reporte que el estudiante dicta; la IA lo transcribe y elige la categoría. | `ReportarPorVoz` (sprint 3) |
| Reporte falso | Reporte marcado por moderación como malintencionado. Deja de verse en el mapa. | `Reporte.marcar_como_falso()` (sprint 2) |

## Pertenencias (módulo Premium)

| Término | Significado | En el código |
|---|---|---|
| Pertenencia | Objeto del estudiante que lleva un rastreador (mochila, laptop, bolso). | `Pertenencia` |
| Rastreador | Dispositivo IoT (ESP32 + GPS + módem) que envía su ubicación por MQTT. | `Rastreador` |
| Ubicación | Posición reportada por un rastreador en un momento dado, con nivel de batería. | `Ubicacion` |
| Geocerca | Zona circular segura alrededor de un punto. | `Geocerca` |
| Pertenencia alejada | Evento que ocurre cuando un rastreador sale de su geocerca. | `PertenenciaAlejada` |
| Simulador | Programa en Python que se hace pasar por un rastreador hasta que llegue el ESP32. | `simulador/` |

## Suscripciones

| Término | Significado |
|---|---|
| Plan gratis | Registro, mapa y reportes, con publicidad. |
| Premium | Suscripción mensual de 1,99 USD que desbloquea Mis Pertenencias y quita la publicidad. |
