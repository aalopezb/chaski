import Ionicons from '@expo/vector-icons/Ionicons';
import { StyleSheet, Text, View } from 'react-native';

import { BotonPrincipal } from '@/components/Botones';
import { useSesion } from '@/services/SesionContext';
import { colores, fuentes } from '@/theme';

/** Datos de la cuenta y cierre de sesión. La pantalla completa llega en la tarea 5.6. */
export default function Perfil() {
  const { sesion, salir } = useSesion();
  if (!sesion) return null;
  const { nombre_completo, correo } = sesion.estudiante;

  return (
    <View style={styles.pantalla}>
      <View style={styles.circulo}>
        <Ionicons name="person" size={36} color={colores.azul} />
      </View>
      <Text style={styles.nombre}>{nombre_completo}</Text>
      <Text style={styles.correo}>{correo}</Text>
      <View style={styles.boton}>
        <BotonPrincipal texto="Cerrar sesión" onPress={salir} />
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  pantalla: { flex: 1, alignItems: 'center', padding: 32, gap: 8, backgroundColor: colores.fondo },
  circulo: {
    width: 72,
    height: 72,
    borderRadius: 36,
    backgroundColor: colores.azulClaro,
    alignItems: 'center',
    justifyContent: 'center',
    marginBottom: 8,
  },
  nombre: { fontFamily: fuentes.negrita, fontSize: 22, color: colores.texto },
  correo: { fontFamily: fuentes.regular, fontSize: 14, color: colores.textoSecundario },
  boton: { alignSelf: 'stretch', marginTop: 24 },
});
