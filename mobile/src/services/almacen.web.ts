/**
 * Versión para el navegador, que no tiene un almacén cifrado. Solo se usa al desarrollar.
 * Al exportar la web no existe `window`, por eso se revisa antes de usarlo.
 */
const hayNavegador = typeof window !== 'undefined';

export const almacen = {
  leer: async (clave: string): Promise<string | null> =>
    hayNavegador ? window.localStorage.getItem(clave) : null,
  guardar: async (clave: string, valor: string): Promise<void> => {
    if (hayNavegador) window.localStorage.setItem(clave, valor);
  },
  borrar: async (clave: string): Promise<void> => {
    if (hayNavegador) window.localStorage.removeItem(clave);
  },
};
