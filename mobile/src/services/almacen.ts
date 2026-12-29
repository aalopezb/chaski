import * as SecureStore from 'expo-secure-store';

/**
 * Guarda textos cifrados en el celular (Keystore en Android, Keychain en iPhone).
 * En el navegador se usa almacen.web.ts: Metro elige el archivo según la plataforma.
 */
export const almacen = {
  leer: (clave: string): Promise<string | null> => SecureStore.getItemAsync(clave),
  guardar: (clave: string, valor: string): Promise<void> => SecureStore.setItemAsync(clave, valor),
  borrar: (clave: string): Promise<void> => SecureStore.deleteItemAsync(clave),
};
