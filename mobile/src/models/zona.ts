/** Cálculos sobre la parte del mapa que se ve en la pantalla. */

export type Punto = { latitud: number; longitud: number };

/** Centro del mapa y cuántos grados abarca, como lo entrega react-native-maps. */
export type Zona = Punto & { deltaLatitud: number; deltaLongitud: number };

const METROS_POR_GRADO = 111_320;
// Los mismos límites que acepta GET /reportes/cercanos.
const RADIO_MINIMO = 50;
const RADIO_MAXIMO = 5000;

/** Campus de la UCE con sus alrededores. Es lo primero que muestra el mapa. */
export const ZONA_UCE: Zona = {
  latitud: -0.2,
  longitud: -78.504,
  deltaLatitud: 0.018,
  deltaLongitud: 0.018,
};

/** Metros del centro a la esquina: el círculo que cubre todo lo que se ve. */
export function radioVisible(zona: Zona): number {
  const alto = (zona.deltaLatitud / 2) * METROS_POR_GRADO;
  const ancho = (zona.deltaLongitud / 2) * METROS_POR_GRADO * Math.cos(enRadianes(zona.latitud));
  const radio = Math.round(Math.hypot(alto, ancho));
  return Math.min(Math.max(radio, RADIO_MINIMO), RADIO_MAXIMO);
}

/** Distancia aproximada en metros entre dos puntos (fórmula de Haversine). */
export function distanciaMetros(a: Punto, b: Punto): number {
  const deltaLatitud = enRadianes(b.latitud - a.latitud);
  const deltaLongitud = enRadianes(b.longitud - a.longitud);
  const h =
    Math.sin(deltaLatitud / 2) ** 2 +
    Math.cos(enRadianes(a.latitud)) *
      Math.cos(enRadianes(b.latitud)) *
      Math.sin(deltaLongitud / 2) ** 2;
  return 2 * 6_371_000 * Math.asin(Math.sqrt(h));
}

function enRadianes(grados: number): number {
  return (grados * Math.PI) / 180;
}
