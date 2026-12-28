import { router } from 'expo-router';
import { useState } from 'react';
import {
  Alert,
  KeyboardAvoidingView,
  Platform,
  ScrollView,
  StyleSheet,
  Text,
  View,
} from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';

import { BotonPrincipal, Enlace } from '@/components/Botones';
import { CampoTexto } from '@/components/CampoTexto';
import { EncabezadoMarca, PieCreditos } from '@/components/Encabezado';
import { validarContrasenaLogin, validarCorreo } from '@/models/validaciones';
import { colores, fuentes } from '@/theme';

/**
 * Pantalla de inicio de sesión (prototipo 3.1, izquierda).
 * Por ahora solo valida el formato. La conexión con POST /auth/login llega en la tarea 2.9.
 */
export default function Login() {
  const [correo, setCorreo] = useState('');
  const [contrasena, setContrasena] = useState('');
  const [errores, setErrores] = useState<{ correo?: string | null; contrasena?: string | null }>(
    {},
  );

  function iniciarSesion() {
    const nuevos = {
      correo: validarCorreo(correo),
      contrasena: validarContrasenaLogin(contrasena),
    };
    setErrores(nuevos);
    if (nuevos.correo || nuevos.contrasena) return;
    // TODO(2.9): llamar a POST /auth/login y guardar el token antes de entrar.
    // replace (y no push) para que el botón atrás no vuelva al login.
    router.replace('/inicio');
  }

  return (
    <SafeAreaView style={styles.pantalla}>
      <KeyboardAvoidingView
        style={styles.pantalla}
        behavior={Platform.OS === 'ios' ? 'padding' : undefined}
      >
        <ScrollView contentContainerStyle={styles.contenido} keyboardShouldPersistTaps="handled">
          <EncabezadoMarca />

          <View style={styles.titulos}>
            <Text style={styles.titulo}>Tu seguridad, nuestra prioridad</Text>
            <Text style={styles.subtitulo}>Comunidad universitaria conectada y protegida</Text>
          </View>

          <CampoTexto
            etiqueta="Correo institucional"
            icono="mail-outline"
            placeholder="nombre@uce.edu.ec"
            keyboardType="email-address"
            autoCapitalize="none"
            autoComplete="email"
            value={correo}
            onChangeText={(texto) => {
              setCorreo(texto);
              setErrores((e) => ({ ...e, correo: null }));
            }}
            error={errores.correo}
          />
          <CampoTexto
            etiqueta="Contraseña"
            icono="lock-closed-outline"
            placeholder="Ingresa tu contraseña"
            esContrasena
            value={contrasena}
            onChangeText={(texto) => {
              setContrasena(texto);
              setErrores((e) => ({ ...e, contrasena: null }));
            }}
            onSubmitEditing={iniciarSesion}
            error={errores.contrasena}
            style={styles.espacioArriba}
          />

          <View style={styles.olvido}>
            <Enlace
              texto="¿Olvidaste tu contraseña?"
              onPress={() =>
                Alert.alert('Chaski', 'La recuperación de contraseña estará disponible pronto.')
              }
            />
          </View>

          <BotonPrincipal texto="Iniciar sesión" onPress={iniciarSesion} />

          <View style={styles.registro}>
            <Text style={styles.subtitulo}>¿No tienes una cuenta? </Text>
            <Enlace texto="Regístrate" onPress={() => router.push('/registro')} />
          </View>

          <View style={styles.relleno} />
          <PieCreditos />
        </ScrollView>
      </KeyboardAvoidingView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  pantalla: { flex: 1, backgroundColor: colores.fondo },
  contenido: { flexGrow: 1, paddingHorizontal: 24, paddingTop: 48, paddingBottom: 24 },
  titulos: { alignItems: 'center', marginTop: 28, marginBottom: 32, gap: 6 },
  titulo: {
    fontFamily: fuentes.negrita,
    fontSize: 22,
    color: colores.texto,
    textAlign: 'center',
  },
  subtitulo: {
    fontFamily: fuentes.regular,
    fontSize: 13,
    color: colores.textoSecundario,
    textAlign: 'center',
  },
  espacioArriba: { marginTop: 16 },
  olvido: { alignItems: 'flex-end', marginTop: 12, marginBottom: 24 },
  registro: { flexDirection: 'row', justifyContent: 'center', alignItems: 'center', marginTop: 20 },
  relleno: { flex: 1, minHeight: 32 },
});
