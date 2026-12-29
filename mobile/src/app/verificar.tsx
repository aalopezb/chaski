import { router, useLocalSearchParams } from 'expo-router';
import { useState } from 'react';
import { ScrollView, StyleSheet, Text, View } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';

import { Aviso } from '@/components/Aviso';
import { BotonPrincipal, Enlace } from '@/components/Botones';
import { CampoTexto } from '@/components/CampoTexto';
import { Logo } from '@/components/Encabezado';
import { validarCodigoVerificacion } from '@/models/validaciones';
import { mensajeDe } from '@/services/api';
import { reenviarCodigo, verificar } from '@/services/identidad';
import { colores, fuentes } from '@/theme';

/** Confirma el correo con el código de 6 dígitos. Se llega desde el registro o desde el login. */
export default function Verificar() {
  const { correo = '' } = useLocalSearchParams<{ correo: string }>();
  const [codigo, setCodigo] = useState('');
  const [errorCodigo, setErrorCodigo] = useState<string | null>(null);
  const [aviso, setAviso] = useState<{ tipo: 'error' | 'exito'; mensaje: string } | null>(null);
  const [ocupado, setOcupado] = useState(false);

  async function ejecutar(accion: () => Promise<void>) {
    if (ocupado) return;
    setOcupado(true);
    setAviso(null);
    try {
      await accion();
    } catch (error) {
      setAviso({ tipo: 'error', mensaje: mensajeDe(error) });
    } finally {
      setOcupado(false);
    }
  }

  function confirmar() {
    const error = validarCodigoVerificacion(codigo);
    setErrorCodigo(error);
    if (error) return;
    ejecutar(async () => {
      await verificar(correo, codigo);
      // dismissTo vuelve al login que ya estaba abierto, en lugar de poner otro encima.
      router.dismissTo({ pathname: '/login', params: { correo, verificado: '1' } });
    });
  }

  function reenviar() {
    ejecutar(async () => {
      const { mensaje } = await reenviarCodigo(correo);
      setCodigo('');
      setAviso({ tipo: 'exito', mensaje });
    });
  }

  return (
    <SafeAreaView style={styles.pantalla}>
      <ScrollView contentContainerStyle={styles.contenido} keyboardShouldPersistTaps="handled">
        <View style={styles.encabezado}>
          <Logo tamano={48} />
          <Text style={styles.titulo}>Confirma tu correo</Text>
          <Text style={styles.subtitulo}>
            Escribe el código de 6 dígitos que enviamos a {correo}. Vence en 15 minutos.
          </Text>
        </View>

        <CampoTexto
          etiqueta="Código de verificación"
          icono="key-outline"
          placeholder="000000"
          keyboardType="number-pad"
          autoComplete="one-time-code"
          maxLength={6}
          value={codigo}
          onChangeText={(texto) => {
            setCodigo(texto.replace(/\D/g, ''));
            setErrorCodigo(null);
          }}
          onSubmitEditing={confirmar}
          error={errorCodigo}
        />
        <Aviso tipo={aviso?.tipo ?? 'error'} mensaje={aviso?.mensaje ?? null} />
        <BotonPrincipal
          texto={ocupado ? 'Un momento...' : 'Confirmar'}
          onPress={confirmar}
          deshabilitado={ocupado}
        />

        <View style={styles.enlaces}>
          <Enlace texto="Enviar otro código" onPress={reenviar} />
          <Enlace texto="Volver al inicio de sesión" onPress={() => router.dismissTo('/login')} />
        </View>
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  pantalla: { flex: 1, backgroundColor: colores.fondo },
  contenido: { paddingHorizontal: 24, paddingTop: 48, paddingBottom: 32, gap: 20 },
  encabezado: { alignItems: 'center', gap: 10 },
  titulo: { fontFamily: fuentes.extranegrita, fontSize: 24, color: colores.texto },
  subtitulo: {
    fontFamily: fuentes.regular,
    fontSize: 13,
    lineHeight: 19,
    color: colores.textoSecundario,
    textAlign: 'center',
  },
  enlaces: { alignItems: 'center', gap: 16 },
});
