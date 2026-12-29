import { router, useLocalSearchParams } from 'expo-router';
import { useEffect, useState } from 'react';
import {
  KeyboardAvoidingView,
  Platform,
  ScrollView,
  StyleSheet,
  Text,
  View,
} from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';

import { Aviso } from '@/components/Aviso';
import { BotonPrincipal, Enlace } from '@/components/Botones';
import { CampoTexto } from '@/components/CampoTexto';
import { EncabezadoMarca, PieCreditos } from '@/components/Encabezado';
import { ModalAyuda } from '@/components/ModalAyuda';
import { validarContrasenaLogin, validarCorreo } from '@/models/validaciones';
import { ErrorDeApi, mensajeDe } from '@/services/api';
import { useSesion } from '@/services/SesionContext';
import { colores, fuentes } from '@/theme';

/**
 * Pantalla de inicio de sesión (prototipo 3.1, izquierda).
 * Si la cuenta todavía no está verificada, lleva a la pantalla del código.
 */
export default function Login() {
  const { entrar } = useSesion();
  // Llegan desde /verificar cuando el correo ya quedó confirmado.
  const parametros = useLocalSearchParams<{ correo?: string; verificado?: string }>();
  const [correo, setCorreo] = useState('');
  const [contrasena, setContrasena] = useState('');
  const [errores, setErrores] = useState<{ correo?: string | null; contrasena?: string | null }>(
    {},
  );
  const [errorServidor, setErrorServidor] = useState<string | null>(null);
  const [enviando, setEnviando] = useState(false);
  const [ayudaVisible, setAyudaVisible] = useState(false);

  useEffect(() => {
    if (parametros.correo) setCorreo(parametros.correo);
  }, [parametros.correo]);

  async function iniciarSesion() {
    if (enviando) return;
    const nuevos = {
      correo: validarCorreo(correo),
      contrasena: validarContrasenaLogin(contrasena),
    };
    setErrores(nuevos);
    if (nuevos.correo || nuevos.contrasena) return;

    setEnviando(true);
    setErrorServidor(null);
    try {
      await entrar(correo, contrasena);
      // replace (y no push) para que el botón atrás no vuelva al login.
      router.replace('/inicio');
    } catch (error) {
      if (error instanceof ErrorDeApi && error.estado === 403) {
        router.push({ pathname: '/verificar', params: { correo } });
      } else {
        setErrorServidor(mensajeDe(error));
      }
    } finally {
      setEnviando(false);
    }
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
              onPress={() => setAyudaVisible(true)}
            />
          </View>

          <View style={styles.accion}>
            <Aviso
              tipo="exito"
              mensaje={
                parametros.verificado && !errorServidor
                  ? 'Tu correo quedó confirmado. Ya puedes iniciar sesión.'
                  : null
              }
            />
            <Aviso tipo="error" mensaje={errorServidor} />
            <BotonPrincipal
              texto={enviando ? 'Entrando...' : 'Iniciar sesión'}
              onPress={iniciarSesion}
              deshabilitado={enviando}
            />
          </View>

          <View style={styles.registro}>
            <Text style={styles.subtitulo}>¿No tienes una cuenta? </Text>
            <Enlace texto="Regístrate" onPress={() => router.push('/registro')} />
          </View>

          <View style={styles.relleno} />
          <PieCreditos />
        </ScrollView>
      </KeyboardAvoidingView>

      <ModalAyuda
        visible={ayudaVisible}
        titulo="Recuperar contraseña"
        mensaje="La recuperación de contraseña estará disponible pronto."
        onCerrar={() => setAyudaVisible(false)}
      />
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
  accion: { gap: 16 },
  registro: { flexDirection: 'row', justifyContent: 'center', alignItems: 'center', marginTop: 20 },
  relleno: { flex: 1, minHeight: 32 },
});
