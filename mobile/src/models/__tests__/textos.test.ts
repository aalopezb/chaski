import { describe, expect, it } from '@jest/globals';

import { haceCuanto, textoDistancia } from '../textos';

const AHORA = new Date('2027-01-05T12:00:00Z');

describe('haceCuanto', () => {
  it.each([
    ['2027-01-05T11:59:40Z', 'ahora mismo'],
    ['2027-01-05T12:00:05Z', 'ahora mismo'], // reloj del celular atrasado
    ['2027-01-05T11:55:00Z', 'hace 5 min'],
    ['2027-01-05T09:30:00Z', 'hace 2 h'],
    ['2027-01-04T11:00:00Z', 'hace 1 día'],
    ['2026-12-30T12:00:00Z', 'hace 6 días'],
  ])('%s es "%s"', (fecha, texto) => {
    expect(haceCuanto(fecha, AHORA)).toBe(texto);
  });
});

describe('textoDistancia', () => {
  it.each([
    [2, 'a 10 m'],
    [87, 'a 90 m'],
    [996, 'a 1,0 km'],
    [1240, 'a 1,2 km'],
  ])('%s metros es "%s"', (metros, texto) => {
    expect(textoDistancia(metros)).toBe(texto);
  });
});
