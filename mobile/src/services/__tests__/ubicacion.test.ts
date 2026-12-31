import { beforeEach, describe, expect, it, jest } from '@jest/globals';
import * as Location from 'expo-location';

import { ErrorDeUbicacion, obtenerUbicacion } from '../ubicacion';

jest.mock('expo-location', () => ({
  Accuracy: { High: 4 },
  requestForegroundPermissionsAsync: jest.fn(),
  hasServicesEnabledAsync: jest.fn(),
  getCurrentPositionAsync: jest.fn(),
}));

const falso = jest.mocked(Location);

function permiso(granted: boolean, canAskAgain = true) {
  falso.requestForegroundPermissionsAsync.mockResolvedValue({
    granted,
    canAskAgain,
  } as Location.LocationPermissionResponse);
}

beforeEach(() => {
  permiso(true);
  falso.hasServicesEnabledAsync.mockResolvedValue(true);
  falso.getCurrentPositionAsync.mockResolvedValue({
    coords: { latitude: -0.2, longitude: -78.5, accuracy: 12 },
  } as Location.LocationObject);
});

describe('obtenerUbicacion', () => {
  it('devuelve el punto y la precisión', async () => {
    await expect(obtenerUbicacion()).resolves.toEqual({
      latitud: -0.2,
      longitud: -78.5,
      precisionMetros: 12,
    });
  });

  it('explica qué hacer si no hay permiso', async () => {
    permiso(false);
    await expect(obtenerUbicacion()).rejects.toThrow('Acepta el permiso');

    permiso(false, false);
    await expect(obtenerUbicacion()).rejects.toThrow('ajustes del celular');
  });

  it('avisa si el GPS está apagado', async () => {
    falso.hasServicesEnabledAsync.mockResolvedValue(false);

    await expect(obtenerUbicacion()).rejects.toThrow('Enciende la ubicación');
  });

  it('si el GPS falla da un error entendible', async () => {
    falso.getCurrentPositionAsync.mockRejectedValue(new Error('E_LOCATION'));

    await expect(obtenerUbicacion()).rejects.toBeInstanceOf(ErrorDeUbicacion);
  });
});
