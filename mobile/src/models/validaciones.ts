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
