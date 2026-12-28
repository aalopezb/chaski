import Ionicons from '@expo/vector-icons/Ionicons';
import { StyleSheet, Text, View } from 'react-native';

import { colores, fuentes } from '@/theme';

type Props = {
  icono: keyof typeof Ionicons.glyphMap;
  titulo: string;
  mensaje: string;
};

/** Pantalla de relleno para las secciones que se construyen en los próximos sprints. */
export function PantallaVacia({ icono, titulo, mensaje }: Props) {
  return (
    <View style={styles.contenedor}>
      <View style={styles.circulo}>
        <Ionicons name={icono} size={36} color={colores.azul} />
      </View>
      <Text style={styles.titulo}>{titulo}</Text>
      <Text style={styles.mensaje}>{mensaje}</Text>
      <Text style={styles.pronto}>Próximamente</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  contenedor: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
    padding: 32,
    gap: 12,
    backgroundColor: colores.fondo,
  },
  circulo: {
    width: 72,
    height: 72,
    borderRadius: 36,
    backgroundColor: colores.azulClaro,
    alignItems: 'center',
    justifyContent: 'center',
  },
  titulo: { fontFamily: fuentes.negrita, fontSize: 22, color: colores.texto },
  mensaje: {
    fontFamily: fuentes.regular,
    fontSize: 14,
    color: colores.textoSecundario,
    textAlign: 'center',
  },
  pronto: { fontFamily: fuentes.regular, fontSize: 12, color: colores.textoPlaceholder },
});
