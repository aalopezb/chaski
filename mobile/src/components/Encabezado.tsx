import MaterialCommunityIcons from '@expo/vector-icons/MaterialCommunityIcons';
import { StyleSheet, Text, View } from 'react-native';

import { colores, fuentes, medidas } from '@/theme';

/**
 * Logo de Chaski. Mientras no tengamos el archivo del logo, se muestra un corredor.
 * Para usar el logo real: guárdenlo en assets/logo.png y cambien el ícono por
 * <Image source={require('../../assets/logo.png')} style={{ width: tamano - 8, height: tamano - 8 }} />
 */
export function Logo({ tamano = 56 }: { tamano?: number }) {
  return (
    <View style={[styles.logo, { width: tamano, height: tamano }]}>
      <MaterialCommunityIcons name="run-fast" size={tamano * 0.6} color={colores.azul} />
    </View>
  );
}

/** Logo + "CHASKI" + "En colaboración con la Universidad Central del Ecuador". */
export function EncabezadoMarca() {
  return (
    <View style={styles.marca}>
      <Logo />
      <View>
        <Text style={styles.nombre}>CHASKI</Text>
        <Text style={styles.colaboracion}>
          EN COLABORACIÓN CON LA{'\n'}UNIVERSIDAD CENTRAL DEL ECUADOR
        </Text>
      </View>
    </View>
  );
}

export function PieCreditos() {
  return (
    <View style={styles.pie}>
      <Text style={styles.pieTexto}>Creado por</Text>
      <Text style={[styles.pieTexto, styles.pieMarca]}>SISTEMX SECURITY</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  logo: {
    backgroundColor: colores.blanco,
    borderRadius: medidas.radio,
    alignItems: 'center',
    justifyContent: 'center',
    shadowColor: '#0F172A',
    shadowOpacity: 0.1,
    shadowRadius: 12,
    shadowOffset: { width: 0, height: 4 },
    elevation: 3,
  },
  marca: { flexDirection: 'row', alignItems: 'center', justifyContent: 'center', gap: 12 },
  nombre: { fontFamily: fuentes.extranegrita, fontSize: 24, color: colores.azulOscuro },
  colaboracion: {
    fontFamily: fuentes.negrita,
    fontSize: 9,
    lineHeight: 12,
    color: colores.dorado,
  },
  pie: { alignItems: 'center' },
  pieTexto: { fontFamily: fuentes.regular, fontSize: 11, color: colores.textoSecundario },
  pieMarca: { fontFamily: fuentes.negrita, letterSpacing: 1 },
});
