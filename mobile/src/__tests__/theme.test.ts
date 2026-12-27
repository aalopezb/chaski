import { describe, expect, it } from '@jest/globals';

import { colores, coloresCategoria } from '../theme';

const HEX = /^#[0-9A-F]{6}$/;

describe('línea gráfica', () => {
  it('todos los colores son hexadecimales #RRGGBB', () => {
    for (const color of [...Object.values(colores), ...Object.values(coloresCategoria)]) {
      expect(color).toMatch(HEX);
    }
  });

  it('hay un color por cada categoría del mapa', () => {
    expect(Object.keys(coloresCategoria)).toEqual(['rojo', 'amarillo', 'verde', 'gris']);
  });
});
