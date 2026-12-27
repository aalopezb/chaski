import Ionicons from '@expo/vector-icons/Ionicons';
import { useState } from 'react';
import { Pressable, StyleSheet, Text, TextInput, type TextInputProps, View } from 'react-native';

import { colores, fuentes, medidas } from '@/theme';

type Props = TextInputProps & {
  etiqueta?: string;
  icono: keyof typeof Ionicons.glyphMap;
  error?: string | null;
  esContrasena?: boolean;
};

/** Campo con etiqueta, ícono a la izquierda, bordes redondeados y mensaje de error. */
export function CampoTexto({ etiqueta, icono, error, esContrasena, style, ...props }: Props) {
  const [oculto, setOculto] = useState(true);
  const [enfocado, setEnfocado] = useState(false);

  const colorBorde = error ? colores.error : enfocado ? colores.azul : colores.borde;

  return (
    <View style={style}>
      {etiqueta ? <Text style={styles.etiqueta}>{etiqueta}</Text> : null}
      <View style={[styles.caja, { borderColor: colorBorde }]}>
        <Ionicons name={icono} size={20} color={colores.textoSecundario} />
        <TextInput
          style={styles.input}
          placeholderTextColor={colores.textoPlaceholder}
          secureTextEntry={esContrasena && oculto}
          autoCorrect={false}
          onFocus={() => setEnfocado(true)}
          onBlur={() => setEnfocado(false)}
          {...props}
        />
        {esContrasena ? (
          <Pressable
            onPress={() => setOculto(!oculto)}
            hitSlop={8}
            accessibilityLabel={oculto ? 'Mostrar contraseña' : 'Ocultar contraseña'}
          >
            <Ionicons
              name={oculto ? 'eye-outline' : 'eye-off-outline'}
              size={20}
              color={colores.textoSecundario}
            />
          </Pressable>
        ) : null}
      </View>
      {error ? <Text style={styles.error}>{error}</Text> : null}
    </View>
  );
}

const styles = StyleSheet.create({
  etiqueta: {
    fontFamily: fuentes.seminegrita,
    fontSize: 13,
    color: colores.texto,
    marginBottom: 8,
  },
  caja: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 10,
    backgroundColor: colores.blanco,
    borderWidth: 1,
    borderRadius: medidas.radio,
    paddingHorizontal: 14,
    height: 52,
  },
  input: {
    flex: 1,
    height: '100%',
    fontFamily: fuentes.regular,
    fontSize: 14,
    color: colores.texto,
  },
  error: {
    fontFamily: fuentes.regular,
    fontSize: 12,
    color: colores.error,
    marginTop: 6,
    marginLeft: 4,
  },
});
