# Ruta Quisqueya

Web de reserva de transporte turístico en República Dominicana, para clientes y personal, en español e inglés.

## Qué incluye

**Clientes**
- Reserva en 3 pasos: traslado de aeropuerto (PUJ, SDQ, POP, STI, LRM, AZS), excursión, viaje entre ciudades o chófer por horas.
- Mapa de RD con la ruta, distancia, tiempo y precio en US$ o RD$.
- Vehículos del sedán al autobús, extras (silla infantil, equipaje especial, parada en supermercado, bebidas, letrero, accesibilidad), recargo nocturno, descuento ida y vuelta y códigos promocionales.
- Mis viajes: estado en tiempo real, datos del conductor, comprobante con QR, cancelación, valoración y aviso de novedades.
- Excursiones (Saona, ballenas en Samaná, Zona Colonial, Hoyo Azul, Macao, Los Haitises, 27 Charcos, Jarabacoa) y página de ayuda.

**Personal**
- Indicadores, agenda de 7 días, listado de reservas con filtros.
- Cambio de estado, asignación de conductor y vehículo, notas internas.
- Avisos al cliente en su idioma: correo automático vía Gmail al guardar, recordatorios de mañana en lote y mensaje de WhatsApp listo para enviar.
- Flota y conductores, tipo de cambio, ajuste de tarifas, códigos promocionales y aviso general.

## Cómo funciona

`index.html` es una sola página sin dependencias de compilación.

- Publicada como artefacto de Claude, usa la base de datos compartida del artefacto: cada cliente ve solo sus reservas y el personal (editores) ve todas. El correo se envía desde el Gmail conectado de quien está en el panel.
- Abierta en cualquier otro sitio (por ejemplo, en local o en GitHub Pages) funciona en **modo demostración**: los datos se guardan solo en el navegador y se puede cambiar entre vista de cliente y de personal.

Nombre, teléfonos, conductores y flota son datos de ejemplo; los precios son orientativos.
