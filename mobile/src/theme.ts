/**
 * Línea gráfica de Chaski: colores, fuentes y medidas.
 *
 * Los valores se tomaron de las pantallas del prototipo del informe (sección 3).
 * Si la línea gráfica de Figma trae otros códigos exactos, se cambian solo aquí.
 */

export const colores = {
  // Marca
  azul: '#2563EB', // botones principales y enlaces
  azulOscuro: '#0C2D58', // texto "CHASKI" del logo
  azulClaro: '#EEF4FF', // fondo de íconos
  dorado: '#9A7A36', // texto "En colaboración con la UCE"

  // Textos
  texto: '#142B4E', // títulos (azul marino del prototipo)
  textoSecundario: '#64748B', // subtítulos y ayudas
  textoPlaceholder: '#94A3B8',

  // Superficies
  blanco: '#FFFFFF',
  fondo: '#F5F8FF',
  borde: '#E2E8F0',
  error: '#DC2626',
  exito: '#16A34A',
} as const;

/** Colores de las cuatro categorías del mapa colaborativo. */
export const coloresCategoria = {
  rojo: '#DC3C46', // Incidentes / Inseguridad
  amarillo: '#EBA833', // Precaución
  verde: '#18A556', // Lugares seguros
  gris: '#64748B', // Otros
} as const;

/** Nombres de las variantes de Inter que se cargan en src/app/_layout.tsx. */
export const fuentes = {
  regular: 'Inter_400Regular',
  media: 'Inter_500Medium',
  seminegrita: 'Inter_600SemiBold',
  negrita: 'Inter_700Bold',
  extranegrita: 'Inter_800ExtraBold',
} as const;

export const medidas = {
  radio: 14,
  espacio: 16,
  alturaBoton: 52,
} as const;
