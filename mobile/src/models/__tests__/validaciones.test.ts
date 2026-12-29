import { describe, expect, it } from '@jest/globals';

import {
  normalizarCodigoDactilar,
  validarCodigoDactilar,
  validarCodigoVerificacion,
  validarConfirmacion,
  validarContrasenaLogin,
  validarContrasenaNueva,
  validarCorreo,
  validarNombre,
} from '../validaciones';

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

// --- Registro (tarea 1.7) ---

describe('validarNombre', () => {
  it.each(['Abel', 'María José', 'Benalcázar', "O'Neil"])('acepta %s', (nombre) => {
    expect(validarNombre(nombre)).toBeNull();
  });

  it.each(['', 'A', 'Abel123', 'x'.repeat(51)])('rechaza "%s"', (nombre) => {
    expect(validarNombre(nombre)).not.toBeNull();
  });

  it('usa el nombre del campo en el mensaje', () => {
    expect(validarNombre('', 'apellido')).toBe('Ingresa tu apellido');
  });
});

describe('validarCodigoDactilar', () => {
  it.each(['V4343V', 'v4343v', ' E1234A '])('acepta %s', (codigo) => {
    expect(validarCodigoDactilar(codigo)).toBeNull();
  });

  it.each([
    ['', 'Ingresa el código dactilar'],
    ['V4343', 'Deben ser los 6 primeros caracteres'],
    ['V4343V4242', 'Deben ser los 6 primeros caracteres'],
    ['443434', 'Formato: letra, 4 números y letra (ej. V4343V)'],
    ['VV343V', 'Formato: letra, 4 números y letra (ej. V4343V)'],
  ])('rechaza "%s"', (codigo, mensaje) => {
    expect(validarCodigoDactilar(codigo)).toBe(mensaje);
  });

  it('normaliza a mayúsculas sin espacios', () => {
    expect(normalizarCodigoDactilar(' v43 43v ')).toBe('V4343V');
  });
});

describe('contraseña nueva', () => {
  it.each([
    ['Chaski2026', true],
    ['corta1', false],
    ['solotexto', false],
    ['12345678', false],
  ])('%s es válida: %s', (contrasena, valida) => {
    expect(validarContrasenaNueva(contrasena) === null).toBe(valida);
  });

  it('compara la confirmación', () => {
    expect(validarConfirmacion('Chaski2026', 'Chaski2026')).toBeNull();
    expect(validarConfirmacion('Chaski2026', 'Chaski2025')).toBe('Las contraseñas no coinciden');
    expect(validarConfirmacion('Chaski2026', '')).toBe('Repite la contraseña');
  });
});

describe('validarCodigoVerificacion', () => {
  it.each([
    ['048213', null],
    ['', 'Ingresa el código'],
    ['1234', 'El código tiene 6 números'],
    ['12a456', 'El código tiene 6 números'],
  ])('"%s"', (codigo, esperado) => {
    expect(validarCodigoVerificacion(codigo)).toBe(esperado);
  });
});
