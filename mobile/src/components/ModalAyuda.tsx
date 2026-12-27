import { Modal, Pressable, StyleSheet, Text, View } from 'react-native';

import { colores, fuentes, medidas } from '@/theme';

type Props = {
  visible: boolean;
  titulo: string;
  mensaje: string;
  onCerrar: () => void;
};

/** Ventana pequeña con una explicación y un botón "Entendido". */
export function ModalAyuda({ visible, titulo, mensaje, onCerrar }: Props) {
  return (
    <Modal visible={visible} transparent animationType="fade" onRequestClose={onCerrar}>
      <Pressable style={styles.fondo} onPress={onCerrar}>
        <View style={styles.caja}>
          <Text style={styles.titulo}>{titulo}</Text>
          <Text style={styles.mensaje}>{mensaje}</Text>
          <Pressable onPress={onCerrar} style={styles.boton} accessibilityRole="button">
            <Text style={styles.textoBoton}>Entendido</Text>
          </Pressable>
        </View>
      </Pressable>
    </Modal>
  );
}

const styles = StyleSheet.create({
  fondo: {
    flex: 1,
    backgroundColor: 'rgba(15, 23, 42, 0.45)',
    justifyContent: 'center',
    padding: 32,
  },
  caja: { backgroundColor: colores.blanco, borderRadius: medidas.radio, padding: 20, gap: 12 },
  titulo: { fontFamily: fuentes.negrita, fontSize: 18, color: colores.texto },
  mensaje: {
    fontFamily: fuentes.regular,
    fontSize: 14,
    lineHeight: 20,
    color: colores.textoSecundario,
  },
  boton: { alignSelf: 'flex-end', paddingVertical: 8, paddingHorizontal: 4 },
  textoBoton: { fontFamily: fuentes.seminegrita, fontSize: 14, color: colores.azul },
});
