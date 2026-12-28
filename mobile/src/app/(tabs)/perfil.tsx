import { PantallaVacia } from '@/components/PantallaVacia';
import { seccion } from '@/models/secciones';

export default function Perfil() {
  const { titulo, mensaje } = seccion('perfil');
  return <PantallaVacia icono="person" titulo={titulo} mensaje={mensaje} />;
}
