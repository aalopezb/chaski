/**
 * Validaciones de formato de los formularios.
 *
 * Devuelven null si el valor es válido, o el mensaje de error para mostrar bajo el campo.
 * El backend vuelve a validar todo: esto solo ayuda al estudiante a corregir rápido.
 */

export const DOMINIO_UCE = '@uce.edu.ec';
const PATRON_CORREO = /^[a-z0-9._%+-]+@uce\.edu\.ec$/;

export function validarCorreo(correo: string): string | null {
  const limpio = (correo ?? '').trim().toLowerCase();
  if (!limpio) return 'Ingresa tu correo institucional';
  if (!limpio.endsWith(DOMINIO_UCE)) return `Usa tu correo ${DOMINIO_UCE}`;
  if (!PATRON_CORREO.test(limpio)) return 'El correo no tiene un formato válido';
  return null;
}

export function validarContrasenaLogin(contrasena: string): string | null {
  if (!contrasena) return 'Ingresa tu contraseña';
  return null;
}

// --- Registro verificado (tarea 1.7) ---

const PATRON_NOMBRE = /^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ' -]{2,50}$/;
const PATRON_CODIGO_DACTILAR = /^[A-Z]\d{4}[A-Z]$/;
export const MIN_CARACTERES_CONTRASENA = 8;

export function validarNombre(valor: string, campo = 'nombre'): string | null {
  const limpio = (valor ?? '').trim();
  if (!limpio) return `Ingresa tu ${campo}`;
  if (!PATRON_NOMBRE.test(limpio)) return `El ${campo} solo puede tener letras (2 a 50)`;
  return null;
}

export function normalizarCodigoDactilar(valor: string): string {
  return (valor ?? '').trim().toUpperCase().replace(/\s/g, '');
}

/** Los 6 primeros caracteres del código del reverso de la cédula, por ejemplo V4343V. */
export function validarCodigoDactilar(valor: string): string | null {
  const codigo = normalizarCodigoDactilar(valor);
  if (!codigo) return 'Ingresa el código dactilar';
  if (codigo.length !== 6) return 'Deben ser los 6 primeros caracteres';
  if (!PATRON_CODIGO_DACTILAR.test(codigo)) return 'Formato: letra, 4 números y letra (ej. V4343V)';
  return null;
}

export function validarContrasenaNueva(contrasena: string): string | null {
  if (!contrasena) return 'Crea una contraseña';
  if (contrasena.length < MIN_CARACTERES_CONTRASENA) {
    return `Mínimo ${MIN_CARACTERES_CONTRASENA} caracteres`;
  }
  if (!/[A-Za-z]/.test(contrasena) || !/\d/.test(contrasena)) return 'Debe tener letras y números';
  return null;
}

export function validarConfirmacion(contrasena: string, confirmacion: string): string | null {
  if (!confirmacion) return 'Repite la contraseña';
  if (contrasena !== confirmacion) return 'Las contraseñas no coinciden';
  return null;
}

// --- Verificación del correo (tarea 2.9) ---

export function validarCodigoVerificacion(codigo: string): string | null {
  if (!codigo) return 'Ingresa el código';
  if (!/^\d{6}$/.test(codigo)) return 'El código tiene 6 números';
  return null;
}
