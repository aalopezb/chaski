import { describe, expect, it } from '@jest/globals';

import { aplicarEvento, type Evento } from '../eventos';
import type { Reporte } from '../reporte';
import { ZONA_UCE } from '../zona';

function reporte(id: string, cambios: Partial<Reporte> = {}): Reporte {
  return {
    id,
    categoria: 'rojo',
    categoria_nombre: 'Incidentes / Inseguridad',
    descripcion: null,
    latitud: ZONA_UCE.latitud,
    longitud: ZONA_UCE.longitud,
    creado_en: '2027-01-05T12:00:00Z',
    ...cambios,
  };
}

const LISTA = [reporte('a'), reporte('b')];
const ids = (lista: Reporte[]) => lista.map((r) => r.id);

describe('aplicarEvento', () => {
  it('agrega un reporte nuevo que está a la vista', () => {
    const nueva = aplicarEvento(LISTA, { tipo: 'reporte_nuevo', reporte: reporte('c') }, ZONA_UCE);

    expect(ids(nueva)).toEqual(['a', 'b', 'c']);
    expect(ids(LISTA)).toEqual(['a', 'b']);
  });

  it('ignora un reporte que está fuera de la zona', () => {
    const lejos = reporte('c', { latitud: -2.17, longitud: -79.92 }); // Guayaquil

    expect(aplicarEvento(LISTA, { tipo: 'reporte_nuevo', reporte: lejos }, ZONA_UCE)).toBe(LISTA);
  });

  it('no duplica: si ya estaba, lo actualiza', () => {
    const cambiado = reporte('a', { descripcion: 'Con más datos' });
    const nueva = aplicarEvento(LISTA, { tipo: 'reporte_nuevo', reporte: cambiado }, ZONA_UCE);

    expect(ids(nueva)).toEqual(['a', 'b']);
    expect(nueva[0].descripcion).toBe('Con más datos');
  });

  it('quita un reporte retirado por moderación', () => {
    expect(ids(aplicarEvento(LISTA, { tipo: 'reporte_retirado', id: 'a' }, ZONA_UCE))).toEqual([
      'b',
    ]);
  });

  it('no se rompe con un evento desconocido', () => {
    const raro = { tipo: 'otra_cosa' } as unknown as Evento;

    expect(aplicarEvento(LISTA, raro, ZONA_UCE)).toBe(LISTA);
  });
});
