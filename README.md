# Sistema Nacional de Información para las Personas Usuarias del Transporte Público

Documentación de la ejecución del proyecto InfoTP.

## Documentación

El sitio usa Nuxt UI, Nuxt Content y Nuxt Studio. Requiere Node.js 26 y pnpm
12.26.0 (la versión está fijada en `docs/package.json`). Desde `docs/`:

```sh
pnpm install
pnpm dev
```

Abra `http://localhost:3000` y use el botón de Studio para editar las páginas
en `docs/content/`. Los cambios se guardan en los archivos locales; deben
confirmarse con Git. `pnpm build` genera la aplicación con servidor para
Vercel. No use `pnpm generate` para producción: el sitio estático no incluye
las rutas de autenticación y publicación de Studio.

### Publicación en Vercel

El dominio de producción es `https://tpcr.simovi.org` y la rama de
producción y publicación de Studio es `docs`. El repositorio de despliegue
es `simovilab/tpcr`, que es público.

1. Confirme los cambios de la migración y súbalos a la rama `docs` del
   repositorio `simovilab/tpcr`.
2. Importe el repositorio `simovilab/tpcr` en Vercel usando la integración
   de GitHub existente.
3. Configure **Root Directory** como `docs`, **Framework Preset** como
   **Nuxt** y **Node.js Version** como **26.x**. Mantenga **Output Directory**
   en su valor automático: no lo cambie a `.output/public`.
4. Configure **Production Branch** como `docs`. Los comandos de instalación
   y compilación están en `docs/vercel.json`; la compilación ejecuta ESLint,
   TypeScript, las pruebas y `nuxt build` antes de publicar.
5. Active **Automatically expose System Environment Variables**. Los comandos
   de Vercel ejecutan explícitamente pnpm 12.26.0 mediante `npx`, sin depender
   de la detección de Corepack. Elimine `ENABLE_EXPERIMENTAL_COREPACK` si lo
   había añadido. La versión debe coincidir con `docs/package.json` y CI.
6. Añada `tpcr.simovi.org` en **Settings → Domains**, asociado a producción.
   En la zona DNS de `simovi.org`, cree el registro CNAME `tpcr` con el
   destino exacto indicado por Vercel. Espere la validación del dominio y
   del certificado HTTPS; no cambie los registros de otros servicios.

### Autenticación de Studio

La conexión entre GitHub y Vercel permite desplegar, pero no sustituye la
aplicación OAuth necesaria para autenticar a quienes editan con Studio.

1. Cree una aplicación OAuth en
   [GitHub Developer Settings](https://github.com/settings/developers):
   - **Homepage URL**: `https://tpcr.simovi.org`
   - **Authorization callback URL**:
     `https://tpcr.simovi.org/__nuxt_studio/auth/github`
2. Añada en Vercel, solo para **Production**, las variables
   `NUXT_STUDIO_AUTH_GITHUB_CLIENT_ID` y
   `NUXT_STUDIO_AUTH_GITHUB_CLIENT_SECRET`. No guarde sus valores en Git;
   `docs/.env.example` contiene únicamente los nombres.
3. Vuelva a desplegar y abra `https://tpcr.simovi.org/_studio`. Autorice la
   aplicación OAuth para publicar en el repositorio y acceder a la organización
   si GitHub lo solicita. La cuenta editora necesita permiso para escribir
   en la rama `docs`.

Al publicar, Studio crea un commit en `docs/content/` o `docs/public/` de
la rama `docs`. La integración Git de Vercel inicia otra compilación y
actualiza producción únicamente si pasan sus validaciones. GitHub Actions
también valida las solicitudes de cambio y los pushes a `docs`, sin
desplegar en GitHub Pages ni requerir secretos de Vercel.

Otras ramas generan despliegues de vista previa. Para editar desde una vista
previa, configure una aplicación OAuth independiente con una URL de callback
estable y credenciales limitadas a ese entorno; no reutilice las credenciales
de producción. Studio detecta la rama del despliegue mediante las variables
de sistema de Vercel. Las protecciones de rama deben permitir su flujo de
publicación; si exigen solicitudes de cambio, no será posible publicar
directamente desde Studio.

Después del primer despliegue, compruebe el acceso público al sitio, el inicio
de sesión en Studio y la publicación de una edición pequeña. El commit debe
aparecer en la rama `docs` y desencadenar un despliegue de producción correcto.

La configuración parte de la plantilla oficial
[Nuxt UI Docs](https://github.com/nuxt-ui-templates/docs), con sus herramientas
de ESLint, TypeScript, estilos e imágenes sociales. No se incluyen las
integraciones opcionales de IA ni el contenido de demostración. Las
dependencias adicionales se gestionan con `pnpm add` o `pnpm remove`;
`pnpm lint`, `pnpm typecheck`, `pnpm test` y `pnpm build` validan el sitio.

Los diagramas Mermaid se renderizan con [Pele](https://pele.run/) mediante
un componente Prose sin transformar los bloques Markdown, para conservarlos
al editar con Studio. Pele admite la sintaxis de Mermaid 12.1.
Nuxt Content sigue analizando y almacenando Markdown con MDC; un adaptador
convierte su árbol al formato de Comark para renderizarlo, también durante
la vista previa de Studio. MDC permanece como dependencia de Nuxt Content.
Para usar un componente de Nuxt UI en Markdown, impórtelo desde `#components`
y agréguelo al mapa `components` en `docs/app/pages/[...slug].vue`. Por
ejemplo, `UMarquee` se usa como `::u-marquee` en `docs/content/index.md`.

Para generar una imagen PNG de alta resolución a partir de un SVG, con Google
Chrome o Chromium instalado:

```sh
uv run python scripts/render_site_architecture.py docs/public/nomenclature.svg
```

El comando genera `docs/public/nomenclature_hires.png` a cuatro veces la
resolución del SVG y con fondo transparente. Sustituye la ruta para convertir
otro SVG; si ya existe un PNG con el sufijo `_hires`, se sobrescribe. Sin
argumentos, el comando sigue generando `docs/public/site_architecture_hires.png`.

| Código | Nombre                                                | Tipo de resultado                     |
| ------ | ----------------------------------------------------- | ------------------------------------- |
| C1P1   | Documentación de datos GTFS Schedule y Alerts         | Sitio web estático (público)          |
| C1P2   | Publicación de datos GTFS Schedule                    | URL estable (público)                 |
| C1P3   | Gobernanza de datos y sistemas tecnológicos           | Documento (reporte interno)           |
| C2P1   | Base de datos especializada para GTFS                 | Base de datos                         |
| C2P2   | Editor web administrativo de GTFS Schedule            | Interfaz web administrativa (interna) |
| C2P3   | Documentación y manual operativo del editor GTFS      | Sitio web estático (público)          |
| C3P1   | Documentación y lineamientos de alertas operativas    | Sitio web estático (público)          |
| C3P2   | Sistema web de gestión de alertas operativas          | Interfaz web administrativa (interna) |
| C4P1   | Interfaz de acceso a datos estructurados              | Interfaz programación aplicaciones    |
| C4P2   | Interfaz de datos en tiempo real y eventos            | Interfaz programación aplicaciones    |
| C4P3   | Interfaz de consultas semánticas y contextuales       | Interfaz programación aplicaciones    |
| C4P4   | Interfaz de servicios computacionales                 | Interfaz programación aplicaciones    |
| C4P5   | Documentación y portal para desarrolladores           | Sitio web estático (público)          |
| C5P1   | Sitio web oficial del transporte público              | Sitio web interactivo (público)       |
| C5P2   | Interfaz administrativa para la gestión de contenidos | Interfaz web administrativa (interna) |
| C6P1   | Revisión de nomenclatura                              | Documento (reporte interno)           |
| C6P2   | Manual de comunicación visual                         | Sitio web estático                    |
| C6P3   | Manual técnico de señalización                        | Sitio web estático                    |
| C6P4   | Generador automático de señalización                  | Interfaz de línea de comandos         |
| C7P1   | Estrategia y lineamientos de comunicación             | Sitio web estático                    |
| C7P2   | Portafolio institucional de comunicación              | Sitio web estático                    |
| INF1   | Informes bimestrales                                  | Documentos (reportes internos)        |
| INF2   | Informes semestrales                                  | Documentos (reportes internos)        |
| INF3   | Informe final del proyecto                            | Documento (reporte interno)           |

## Repositorios

| Código | Nombre                                                | `github.com/simovilab`                                           |
| ------ | ----------------------------------------------------- | ---------------------------------------------------------------- |
| C1P1   | Documentación de datos GTFS Schedule y Alerts         | [`/infotp-gtfs`](https://github.com/simovilab/infotp-gtfs)       |
| C1P2   | Publicación de datos GTFS Schedule                    | [`/infotp-gtfs`](https://github.com/simovilab/infotp-gtfs)       |
| C1P3   | Gobernanza de datos y sistemas tecnológicos           | [`/infotp`](https://github.com/simovilab/infotp)                 |
| C2P1   | Base de datos especializada para GTFS                 | [`/infotp-db`](https://github.com/simovilab/infotp-db)           |
| C2P2   | Editor web administrativo de GTFS Schedule            | [`/databus-editor`](https://github.com/simovilab/databus-editor) |
| C2P3   | Documentación y manual operativo del editor GTFS      | [`/databus-editor`](https://github.com/simovilab/databus-editor) |
| C3P1   | Documentación y lineamientos de alertas operativas    | [`/databus-editor`](https://github.com/simovilab/databus-editor) |
| C3P2   | Sistema web de gestión de alertas operativas          | [`/databus-editor`](https://github.com/simovilab/databus-editor) |
| C4P1   | Interfaz de acceso a datos estructurados              | [`/infobus`](https://github.com/simovilab/infobus)               |
| C4P2   | Interfaz de datos en tiempo real y eventos            | [`/infobus`](https://github.com/simovilab/infobus)               |
| C4P3   | Interfaz de consultas semánticas y contextuales       | [`/infobus`](https://github.com/simovilab/infobus)               |
| C4P4   | Interfaz de servicios computacionales                 | [`/infobus`](https://github.com/simovilab/infobus)               |
| C4P5   | Documentación y portal para desarrolladores           | [`/infobus`](https://github.com/simovilab/infobus)               |
| C5P1   | Sitio web oficial del transporte público              | [`/infobus-web`](https://github.com/simovilab/infobus-web)       |
| C5P2   | Interfaz administrativa para la gestión de contenidos | [`/infobus-cms`](https://github.com/simovilab/infobus-cms)       |
| C6P1   | Revisión de nomenclatura                              | [`/infotp`](https://github.com/simovilab/infotp)                 |
| C6P2   | Manual de comunicación visual                         | [`/infotp-visual`](https://github.com/simovilab/infotp-visual)   |
| C6P3   | Manual técnico de señalización                        | [`/infotp-visual`](https://github.com/simovilab/infotp-visual)   |
| C6P4   | Generador automático de señalización                  | [`/infobus-py`](https://github.com/simovilab/infobus-py)         |
| C7P1   | Estrategia y lineamientos de comunicación             | [`/infotp-com`](https://github.com/simovilab/infotp-com)         |
| C7P2   | Portafolio institucional de comunicación              | [`/infotp-com`](https://github.com/simovilab/infotp-com)         |
| INF1   | Informes bimestrales                                  | [`/infotp`](https://github.com/simovilab/infotp)                 |
| INF2   | Informes semestrales                                  | [`/infotp`](https://github.com/simovilab/infotp)                 |
| INF3   | Informe final del proyecto                            | [`/infotp`](https://github.com/simovilab/infotp)                 |

## Tecnologías o formatos de entregables

| Código | Nombre                        | Tecnología o formato    |
| ------ | ----------------------------- | ----------------------- |
| C1P1   | Documentación GTFS            | Nuxt UI Docs            |
| C1P2   | Publicación GTFS Schedule     | Archivo ZIP             |
| C1P3   | Gobernanza                    | Documento PDF           |
| C2P1   | Base de datos                 | SQL, DBML, Mermaid      |
| C2P2   | Editor web GTFS               | Nuxt                    |
| C2P3   | Documentación editor GTFS     | Nuxt UI Docs            |
| C3P1   | Documentación alertas         | Nuxt UI Docs            |
| C3P2   | Sistema web de alertas        | Nuxt                    |
| C4P1   | Datos estructurados           | Django REST Framework   |
| C4P2   | Datos en tiempo real          | Django Channels         |
| C4P3   | Consultas semánticas          | MCP, SPARQL, PostgreSQL |
| C4P4   | Servicios computacionales     | Python, OpenTripPlanner |
| C4P5   | Documentación APIs            | Nuxt UI Docs            |
| C5P1   | Sitio web oficial             | Nuxt                    |
| C5P2   | Gestión de contenidos         | CMS tipo _headless_     |
| C6P1   | Revisión de nomenclatura      | Documento PDF           |
| C6P2   | Manual de comunicación visual | Nuxt UI Docs            |
| C6P3   | Manual de señalización        | Nuxt UI Docs            |
| C6P4   | Generador de señalización     | Python                  |
| C7P1   | Estrategia de comunicación    | Nuxt UI Docs            |
| C7P2   | Portafolio de comunicación    | Nuxt UI Docs            |
| INF1   | Informes bimestrales          | Documento PDF           |
| INF2   | Informes semestrales          | Documento PDF           |
| INF3   | Informe final del proyecto    | Documento PDF           |

## Direcciones URL

`<dominio>` es el dominio principal del proyecto (por determinar).

| Código | Nombre                        | _`<subdominio>.`_ + `<dominio>` + _`/<segmento>`_ |
| ------ | ----------------------------- | ------------------------------------------------- |
| C1P1   | Documentación GTFS            | `<dominio>/gtfs`                                  |
| C1P2   | Publicación GTFS Schedule     | `<dominio>/gtfs/schedule/feed.zip`                |
| C1P3   | Gobernanza                    | N/A                                               |
| C2P1   | Base de datos                 | N/A                                               |
| C2P2   | Editor web GTFS               | `<dominio>/gtfs/editor`                           |
| C2P3   | Documentación editor GTFS     | `<dominio>/gtfs/editor/documentacion`             |
| C3P1   | Documentación alertas         | `<dominio>/gtfs/alertas`                          |
| C3P2   | Sistema web de alertas        | `<dominio>/gtfs/editor/alertas`                   |
| C4P1   | Datos estructurados           | `api.<dominio>`                                   |
| C4P2   | Datos en tiempo real          | `api.<dominio>` + [`/ws`, `/sse`, `/realtime`]    |
| C4P3   | Consultas semánticas          | `mcp.<dominio>`, `sparql.<dominio>`               |
| C4P4   | Servicios computacionales     | [`otp.`, `ml.`] + `<dominio>`                     |
| C4P5   | Documentación APIs            | `api.<dominio>/docs`                              |
| C5P1   | Sitio web oficial             | `<dominio>/`                                      |
| C5P2   | Gestión de contenidos         | `<dominio>/contenidos`                            |
| C6P1   | Revisión de nomenclatura      | N/A                                               |
| C6P2   | Manual de comunicación visual | `<dominio>/marca`                                 |
| C6P3   | Manual de señalización        | `<dominio>/marca/senalizacion`                    |
| C6P4   | Generador de señalización     | `<dominio>/marca/senalizacion/generador`          |
| C7P1   | Estrategia de comunicación    | `<dominio>/comunicacion`                          |
| C7P2   | Portafolio de comunicación    | `<dominio>/comunicacion/portafolio`               |
| INF1   | Informes bimestrales          | N/A                                               |
| INF2   | Informes semestrales          | N/A                                               |
| INF3   | Informe final del proyecto    | N/A                                               |
