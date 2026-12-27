import Ionicons from '@expo/vector-icons/Ionicons';
import { Pressable, StyleSheet, Text } from 'react-native';

import { colores, fuentes, medidas } from '@/theme';

type BotonProps = {
  texto: string;
  onPress: () => void;
  deshabilitado?: boolean;
};

/** Botón azul de ancho completo con flecha, como "Iniciar sesión". */
export function BotonPrincipal({ texto, onPress, deshabilitado }: BotonProps) {
  return (
    <Pressable
      onPress={onPress}
      disabled={deshabilitado}
      accessibilityRole="button"
      style={({ pressed }) => [
        styles.boton,
        pressed && styles.presionado,
        deshabilitado && styles.deshabilitado,
      ]}
    >
      <Text style={styles.texto}>{texto}</Text>
      <Ionicons name="chevron-forward" size={18} color={colores.blanco} />
    </Pressable>
  );
}

/** Texto azul que se puede tocar, como "Regístrate". */
export function Enlace({ texto, onPress }: BotonProps) {
  return (
    <Pressable onPress={onPress} hitSlop={8} accessibilityRole="link">
      <Text style={styles.enlace}>{texto}</Text>
    </Pressable>
  );
}

const styles = StyleSheet.create({
  boton: {
    height: medidas.alturaBoton,
    borderRadius: medidas.radio,
    backgroundColor: colores.azul,
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    gap: 6,
    shadowColor: colores.azul,
    shadowOpacity: 0.3,
    shadowRadius: 12,
    shadowOffset: { width: 0, height: 6 },
    elevation: 4,
  },
  presionado: { opacity: 0.85 },
  deshabilitado: { opacity: 0.5 },
  texto: { fontFamily: fuentes.seminegrita, fontSize: 16, color: colores.blanco },
  enlace: { fontFamily: fuentes.seminegrita, fontSize: 13, color: colores.azul },
});
