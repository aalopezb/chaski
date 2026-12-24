import { StyleSheet, Text, View } from 'react-native';

import { colores, fuentes } from '@/theme';

/** Pantalla temporal hasta que exista el login (tarea 1.6). */
export default function Bienvenida() {
  return (
    <View style={styles.contenedor}>
      <Text style={styles.titulo}>CHASKI</Text>
      <Text style={styles.subtitulo}>Tu seguridad, nuestra prioridad</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  contenedor: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
    backgroundColor: colores.fondo,
  },
  titulo: { fontFamily: fuentes.extranegrita, fontSize: 32, color: colores.azul },
  subtitulo: { fontFamily: fuentes.regular, fontSize: 16, color: colores.textoSecundario },
});
