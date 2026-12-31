import { beforeEach, describe, expect, it, jest } from '@jest/globals';

import { ZONA_UCE } from '@/models/zona';

import { buscarCercanos } from '../reportes';

const fetchFalso = jest.fn<typeof fetch>();

beforeEach(() => {
  fetchFalso.mockReset();
  fetchFalso.mockResolvedValue({ ok: true, status: 200, text: async () => '[]' } as Response);
  globalThis.fetch = fetchFalso as unknown as typeof fetch;
});

describe('buscarCercanos', () => {
  it('pide el centro del mapa y el radio que se ve', async () => {
    await expect(buscarCercanos(ZONA_UCE)).resolves.toEqual([]);

    const url = String(fetchFalso.mock.calls[0][0]);
    expect(url).toContain('/reportes/cercanos?');
    expect(url).toContain('latitud=-0.2&longitud=-78.504');
    expect(url).toMatch(/radio_metros=14\d\d/);
  });
});
