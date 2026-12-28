import { PantallaVacia } from '@/components/PantallaVacia';
import { seccion } from '@/models/secciones';

export default function Reportes() {
  const { titulo, mensaje } = seccion('reportes');
  return <PantallaVacia icono="warning" titulo={titulo} mensaje={mensaje} />;
}
