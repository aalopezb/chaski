import { describe, expect, it } from '@jest/globals';

import { distanciaMetros, radioVisible, ZONA_UCE } from '../zona';

describe('radioVisible', () => {
  it('cubre hasta la esquina de la pantalla', () => {
    // 0.018 grados son unos 2 km: del centro a la esquina hay unos 1.4 km.
    expect(radioVisible(ZONA_UCE)).toBeGreaterThan(1400);
    expect(radioVisible(ZONA_UCE)).toBeLessThan(1430);
  });

  it('respeta los límites de la API', () => {
    expect(radioVisible({ ...ZONA_UCE, deltaLatitud: 5, deltaLongitud: 5 })).toBe(5000);
    expect(radioVisible({ ...ZONA_UCE, deltaLatitud: 0, deltaLongitud: 0 })).toBe(50);
  });
});

describe('distanciaMetros', () => {
  it('0.001 grados son unos 111 metros', () => {
    const norte = { ...ZONA_UCE, latitud: ZONA_UCE.latitud + 0.001 };

    expect(distanciaMetros(ZONA_UCE, norte)).toBeCloseTo(111.2, 0);
    expect(distanciaMetros(ZONA_UCE, ZONA_UCE)).toBe(0);
  });
});
