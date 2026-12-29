import Ionicons from '@expo/vector-icons/Ionicons';
import { router } from 'expo-router';
import { useState } from 'react';
import {
  KeyboardAvoidingView,
  Platform,
  Pressable,
  ScrollView,
  StyleSheet,
  Text,
  View,
} from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';

import { Aviso } from '@/components/Aviso';
import { BotonPrincipal } from '@/components/Botones';
import { CampoTexto } from '@/components/CampoTexto';
import { Logo } from '@/components/Encabezado';
import { ModalAyuda } from '@/components/ModalAyuda';
import {
  normalizarCodigoDactilar,
  validarCodigoDactilar,
  validarConfirmacion,
  validarContrasenaNueva,
  validarCorreo,
  validarNombre,
} from '@/models/validaciones';
import { mensajeDe } from '@/services/api';
import { registrar as crearCuenta } from '@/services/identidad';
import { colores, fuentes } from '@/theme';

const AYUDA_CODIGO =
  'Está en el reverso de tu cédula, arriba a la derecha. ' +
  'Escribe solo los 6 primeros caracteres, por ejemplo V4343V.';

type Campos = {
  nombre: string;
  apellido: string;
  correo: string;
  codigo: string;
  contrasena: string;
  confirmacion: string;
};
type Errores = Partial<Record<keyof Campos, string | null>>;

const VACIO: Campos = {
  nombre: '',
  apellido: '',
  correo: '',
  codigo: '',
  contrasena: '',
  confirmacion: '',
};

/**
 * Pantalla de registro verificado (prototipo 3.1, derecha).
 * Valida el formato, crea la cuenta en la API y pasa a la pantalla del código de verificación.
 */
export default function Registro() {
  const [datos, setDatos] = useState<Campos>(VACIO);
  const [errores, setErrores] = useState<Errores>({});
  const [ayudaVisible, setAyudaVisible] = useState(false);
  const [errorServidor, setErrorServidor] = useState<string | null>(null);
  const [enviando, setEnviando] = useState(false);

  function cambiar(campo: keyof Campos, valor: string) {
    setDatos((d) => ({ ...d, [campo]: valor }));
    setErrores((e) => ({ ...e, [campo]: null }));
  }

  async function registrar() {
    if (enviando) return;
    const nuevos: Errores = {
      nombre: validarNombre(datos.nombre, 'nombre'),
      apellido: validarNombre(datos.apellido, 'apellido'),
      correo: validarCorreo(datos.correo),
      codigo: validarCodigoDactilar(datos.codigo),
      contrasena: validarContrasenaNueva(datos.contrasena),
      confirmacion: validarConfirmacion(datos.contrasena, datos.confirmacion),
    };
    setErrores(nuevos);
    if (Object.values(nuevos).some(Boolean)) return;

    setEnviando(true);
    setErrorServidor(null);
    try {
      const cuenta = await crearCuenta({
        nombre: datos.nombre,
        apellido: datos.apellido,
        correo: datos.correo,
        codigo_dactilar: datos.codigo,
        contrasena: datos.contrasena,
      });
      router.replace({ pathname: '/verificar', params: { correo: cuenta.correo } });
    } catch (error) {
      setErrorServidor(mensajeDe(error));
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
          <Pressable
            onPress={() => (router.canGoBack() ? router.back() : router.replace('/login'))}
            style={styles.volver}
            accessibilityLabel="Volver"
          >
            <Ionicons name="arrow-back" size={22} color={colores.texto} />
          </Pressable>

          <View style={styles.encabezado}>
            <Logo tamano={48} />
            <Text style={styles.comunidad}>COMUNIDAD CHASKI VERIFICADA</Text>
            <View style={styles.escudo}>
              <Ionicons name="shield-checkmark-outline" size={22} color={colores.azul} />
            </View>
            <Text style={styles.titulo}>Crea tu cuenta verificada</Text>
            <Text style={styles.subtitulo}>
              Usa tus datos institucionales para proteger tu identidad y acceder a Chaski.
            </Text>
          </View>

          <View style={styles.fila}>
            <CampoTexto
              style={styles.mitad}
              etiqueta="Nombre"
              icono="person-outline"
              placeholder="Tu nombre"
              autoCapitalize="words"
              value={datos.nombre}
              onChangeText={(v) => cambiar('nombre', v)}
              error={errores.nombre}
            />
            <CampoTexto
              style={styles.mitad}
              etiqueta="Apellido"
              icono="person-outline"
              placeholder="Tu apellido"
              autoCapitalize="words"
              value={datos.apellido}
              onChangeText={(v) => cambiar('apellido', v)}
              error={errores.apellido}
            />
          </View>

          <CampoTexto
            style={styles.espacio}
            etiqueta="Correo institucional"
            icono="mail-outline"
            placeholder="usuario@uce.edu.ec"
            keyboardType="email-address"
            autoCapitalize="none"
            value={datos.correo}
            onChangeText={(v) => cambiar('correo', v)}
            error={errores.correo}
          />

          <View style={[styles.etiquetaConAyuda, styles.espacio]}>
            <Text style={styles.etiqueta}>Código dactilar de la cédula</Text>
            <Pressable
              onPress={() => setAyudaVisible(true)}
              hitSlop={8}
              accessibilityLabel="¿Dónde lo encuentro?"
            >
              <Ionicons name="help-circle-outline" size={18} color={colores.azul} />
            </Pressable>
          </View>
          <CampoTexto
            style={styles.codigo}
            icono="lock-closed-outline"
            placeholder="V4343V"
            autoCapitalize="characters"
            maxLength={6}
            value={datos.codigo}
            onChangeText={(v) => cambiar('codigo', normalizarCodigoDactilar(v))}
            error={errores.codigo}
          />
          <Text style={styles.ayuda}>6 caracteres alfanuméricos</Text>

          <CampoTexto
            style={styles.espacio}
            etiqueta="Contraseña"
            icono="lock-closed-outline"
            placeholder="Mínimo 8 caracteres"
            esContrasena
            value={datos.contrasena}
            onChangeText={(v) => cambiar('contrasena', v)}
            error={errores.contrasena}
          />
          <CampoTexto
            style={styles.espacio}
            etiqueta="Confirmar contraseña"
            icono="lock-closed-outline"
            placeholder="Repite tu contraseña"
            esContrasena
            value={datos.confirmacion}
            onChangeText={(v) => cambiar('confirmacion', v)}
            onSubmitEditing={registrar}
            error={errores.confirmacion}
          />

          <View style={styles.boton}>
            <Aviso tipo="error" mensaje={errorServidor} />
            <BotonPrincipal
              texto={enviando ? 'Creando tu cuenta...' : 'Verificar y Continuar'}
              onPress={registrar}
              deshabilitado={enviando}
            />
          </View>

          <View style={styles.privacidad}>
            <Ionicons name="lock-closed-outline" size={12} color={colores.textoSecundario} />
            <Text style={styles.privacidadTexto}>
              Tus datos se usan únicamente para verificar tu vínculo con la UCE.
            </Text>
          </View>
        </ScrollView>
      </KeyboardAvoidingView>

      <ModalAyuda
        visible={ayudaVisible}
        titulo="Código dactilar"
        mensaje={AYUDA_CODIGO}
        onCerrar={() => setAyudaVisible(false)}
      />
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  pantalla: { flex: 1, backgroundColor: colores.fondo },
  contenido: { paddingHorizontal: 24, paddingTop: 16, paddingBottom: 32 },
  volver: {
    width: 40,
    height: 40,
    borderRadius: 12,
    backgroundColor: colores.blanco,
    alignItems: 'center',
    justifyContent: 'center',
  },
  encabezado: { alignItems: 'center', gap: 8, marginBottom: 24 },
  comunidad: {
    fontFamily: fuentes.negrita,
    fontSize: 10,
    letterSpacing: 0.5,
    color: colores.textoSecundario,
  },
  escudo: {
    width: 40,
    height: 40,
    borderRadius: 12,
    backgroundColor: colores.azulClaro,
    alignItems: 'center',
    justifyContent: 'center',
    marginTop: 4,
  },
  titulo: { fontFamily: fuentes.extranegrita, fontSize: 24, color: colores.texto },
  subtitulo: {
    fontFamily: fuentes.regular,
    fontSize: 13,
    color: colores.textoSecundario,
    textAlign: 'center',
  },
  fila: { flexDirection: 'row', gap: 12 },
  mitad: { flex: 1 },
  espacio: { marginTop: 16 },
  etiquetaConAyuda: { flexDirection: 'row', alignItems: 'center', gap: 6, marginBottom: 8 },
  etiqueta: { fontFamily: fuentes.seminegrita, fontSize: 13, color: colores.texto },
  codigo: { width: 220 },
  ayuda: {
    fontFamily: fuentes.regular,
    fontSize: 11,
    color: colores.textoSecundario,
    marginTop: 6,
  },
  boton: { marginTop: 28, gap: 16 },
  privacidad: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    gap: 6,
    marginTop: 20,
  },
  privacidadTexto: { fontFamily: fuentes.regular, fontSize: 11, color: colores.textoSecundario },
});
