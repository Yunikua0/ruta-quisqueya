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

## Publicar con GitHub Pages

El repositorio ya está listo: `index.html` en la raíz es un documento HTML completo y `.nojekyll` evita que GitHub lo procese con Jekyll.

1. En GitHub, abre **Settings → Pages**.
2. En **Build and deployment**, elige **Source: Deploy from a branch**, rama **main** y carpeta **/ (root)**. Guarda.
3. En uno o dos minutos la web queda en `https://yunikua0.github.io/ruta-quisqueya/`.

GitHub Pages en un repositorio privado necesita un plan de pago (Pro, Team o Enterprise); con el plan gratuito, el repositorio tiene que ser público. La web publicada es pública aunque el repositorio sea privado.

En GitHub Pages la web corre en **modo demostración**: cada visitante ve datos de ejemplo guardados solo en su navegador, puede cambiar entre vista de cliente y de personal, y no se envían correos. Para reservas reales compartidas entre clientes y personal, usa la versión publicada en claude.ai o conecta la página a un servidor propio.

## Instalar en el móvil

La web de GitHub Pages se instala como una app: icono propio, pantalla completa y funciona sin conexión con la última versión que cargó.

- **iPhone:** abre la web en Safari → Compartir → **Añadir a pantalla de inicio**.
- **Android:** abre la web en Chrome → menú ⋮ → **Instalar app** (o «Añadir a la pantalla de inicio»).

Cada vez que se abre, la app pide la página a la red, así que los cambios fusionados en `main` aparecen en uno o dos minutos sin reinstalar nada. Si la app ya estaba abierta, muestra «Hay una versión nueva · Actualizar».

Archivos de la app: `manifest.webmanifest` (nombre, colores e iconos), `sw.js` (guarda la página para usarla sin conexión), `icons/` y `version.json` (identifica cada publicación). Si cambias `sw.js`, cambia también su constante `VERSION`.

Nombre, teléfonos, conductores y flota son datos de ejemplo; los precios son orientativos.
