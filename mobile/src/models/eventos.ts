import type { Reporte } from './reporte';
import { distanciaMetros, radioVisible, type Zona } from './zona';

/** Mensajes que llegan por el WebSocket /ws/reportes. */
export type Evento =
  | { tipo: 'conectado' }
  | { tipo: 'reporte_nuevo' | 'reporte_actualizado'; reporte: Reporte }
  | { tipo: 'reporte_retirado'; id: string };

/** Devuelve la lista del mapa después de un evento, sin modificar la original. */
export function aplicarEvento(lista: Reporte[], evento: Evento, zona: Zona): Reporte[] {
  switch (evento.tipo) {
    case 'reporte_retirado':
      return lista.filter((reporte) => reporte.id !== evento.id);
    case 'reporte_nuevo':
    case 'reporte_actualizado': {
      const { reporte } = evento;
      // Puede llegar uno que ya estaba, por ejemplo si se recargó el mapa justo antes.
      if (lista.some((r) => r.id === reporte.id)) {
        return lista.map((r) => (r.id === reporte.id ? { ...r, ...reporte } : r));
      }
      const estaALaVista = distanciaMetros(zona, reporte) <= radioVisible(zona);
      return estaALaVista ? [...lista, reporte] : lista;
    }
    default:
      return lista; // un tipo que esta versión de la app no conoce
  }
}
