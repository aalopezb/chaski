import { describe, expect, it } from '@jest/globals';

import { SECCIONES, seccion } from '../secciones';

describe('secciones de la barra inferior', () => {
  it('son cuatro y en el orden del prototipo', () => {
    expect(SECCIONES.map((s) => s.titulo)).toEqual([
      'Inicio',
      'Reportes',
      'Pertenencias',
      'Perfil',
    ]);
  });

  it('cada una tiene mensaje', () => {
    expect(SECCIONES.every((s) => s.mensaje.length > 0)).toBe(true);
  });

  it('se buscan por ruta', () => {
    expect(seccion('perfil').titulo).toBe('Perfil');
  });
});
