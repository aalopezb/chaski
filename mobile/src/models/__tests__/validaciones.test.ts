import { describe, expect, it } from '@jest/globals';

import { validarContrasenaLogin, validarCorreo } from '../validaciones';

describe('validarCorreo', () => {
  it.each(['aalopezb@uce.edu.ec', '  Jacaluguillin@UCE.edu.ec ', 'p.sb_2@uce.edu.ec'])(
    'acepta el correo institucional %s',
    (correo) => {
      expect(validarCorreo(correo)).toBeNull();
    },
  );

  it.each([
    ['', 'Ingresa tu correo institucional'],
    ['alguien@gmail.com', 'Usa tu correo @uce.edu.ec'],
    ['con espacio@uce.edu.ec', 'El correo no tiene un formato válido'],
    ['@uce.edu.ec', 'El correo no tiene un formato válido'],
  ])('rechaza "%s"', (correo, mensaje) => {
    expect(validarCorreo(correo)).toBe(mensaje);
  });
});

describe('validarContrasenaLogin', () => {
  it('pide la contraseña si está vacía', () => {
    expect(validarContrasenaLogin('')).toBe('Ingresa tu contraseña');
    expect(validarContrasenaLogin('cualquiera')).toBeNull();
  });
});
