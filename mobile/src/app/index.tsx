import { Redirect } from 'expo-router';

/** La app abre en el login. En el sprint 2, si hay un token guardado, irá directo al inicio. */
export default function Index() {
  return <Redirect href="/login" />;
}
