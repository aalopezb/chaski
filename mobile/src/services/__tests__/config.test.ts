import { describe, expect, it } from '@jest/globals';

import { elegirUrl } from '../config';

describe('elegirUrl', () => {
  it('usa la dirección fija si existe, sin la barra final', () => {
    expect(elegirUrl('https://chaski.example.com/', '192.168.1.5:8081')).toBe(
      'https://chaski.example.com',
    );
  });

  it('si no, usa la IP de la compu que sirve la app', () => {
    expect(elegirUrl(undefined, '192.168.1.5:8081')).toBe('http://192.168.1.5:8000');
    expect(elegirUrl('  ', 'localhost')).toBe('http://localhost:8000');
  });

  it('sin ningún dato usa localhost', () => {
    expect(elegirUrl(undefined, undefined)).toBe('http://localhost:8000');
  });
});
