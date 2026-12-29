import Ionicons from '@expo/vector-icons/Ionicons';
import { StyleSheet, Text, View } from 'react-native';

import { colores, fuentes, medidas } from '@/theme';

type Props = { tipo: 'error' | 'exito'; mensaje: string | null };

/** Mensaje dentro de la pantalla. Se usa en lugar de Alert.alert, que en la web no muestra nada. */
export function Aviso({ tipo, mensaje }: Props) {
  if (!mensaje) return null;
  const color = tipo === 'error' ? colores.error : colores.exito;
  return (
    <View style={[styles.caja, { borderColor: color }]} accessibilityRole="alert">
      <Ionicons
        name={tipo === 'error' ? 'alert-circle-outline' : 'checkmark-circle-outline'}
        size={20}
        color={color}
      />
      <Text style={styles.texto}>{mensaje}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  caja: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 10,
    padding: 12,
    borderWidth: 1,
    borderRadius: medidas.radio,
    backgroundColor: colores.blanco,
  },
  texto: { flex: 1, fontFamily: fuentes.media, fontSize: 13, color: colores.texto },
});
