/** Secciones de la barra de navegación inferior, en el orden del prototipo. */

export type Seccion = {
  ruta: 'inicio' | 'reportes' | 'pertenencias' | 'perfil';
  titulo: string;
  mensaje: string;
};

export const SECCIONES: readonly Seccion[] = [
  {
    ruta: 'inicio',
    titulo: 'Inicio',
    mensaje: 'Aquí estará el mapa colaborativo con los incidentes cercanos.',
  },
  {
    ruta: 'reportes',
    titulo: 'Reportes',
    mensaje: 'Aquí podrás reportar un incidente por voz o de forma manual.',
  },
  {
    ruta: 'pertenencias',
    titulo: 'Pertenencias',
    mensaje: 'Con Premium podrás rastrear tu mochila, laptop o bolso.',
  },
  {
    ruta: 'perfil',
    titulo: 'Perfil',
    mensaje: 'Aquí verás tus datos y tu suscripción.',
  },
];

export function seccion(ruta: Seccion['ruta']): Seccion {
  const encontrada = SECCIONES.find((s) => s.ruta === ruta);
  if (!encontrada) throw new Error(`Sección desconocida: ${ruta}`);
  return encontrada;
}
