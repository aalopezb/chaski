import type { Reporte } from '@/models/reporte';
import { radioVisible, type Zona } from '@/models/zona';

import { peticion } from './api';

/** Reportes activos en la parte del mapa que se ve, del más cercano al centro al más lejano. */
export function buscarCercanos(zona: Zona): Promise<Reporte[]> {
  const parametros = new URLSearchParams({
    latitud: String(zona.latitud),
    longitud: String(zona.longitud),
    radio_metros: String(radioVisible(zona)),
  });
  return peticion(`/reportes/cercanos?${parametros.toString()}`);
}
