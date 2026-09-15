Propuesta de proyecto

**Desarrollo de la Primera Fase del Sistema Nacional de Información para las Personas Usuarias del Transporte Público de Costa Rica**

Abril 2026

# Lista de acrónimos

| Acrónimo         |     | Significado                                                                             |
| ---------------- | --- | --------------------------------------------------------------------------------------- |
| **API**          |     | _Application Programming Interface_ (interfaz programática de aplicaciones)             |
| **ARESEP**       |     | Autoridad Reguladora de los Servicios Públicos                                          |
| **CTP**          |     | Consejo de Transporte Público                                                           |
| **FAIR**         |     | Datos Fáciles de encontrar, Accesibles, Interoperables y Reutilizables                  |
| **GAM**          |     | Gran Área Metropolitana de Costa Rica                                                   |
| **GTFS**         |     | _General Transit Feed Specification_ (estándar de datos abiertos de transporte público) |
| **INCOFER**      |     | Instituto Costarricense de Ferrocarriles                                                |
| **InfoTP**       |     | Modelo del sistema de información del transporte público desarrollado por SIMOVI        |
| **FundaciónUCR** |     | Fundación de la Universidad de Costa Rica para la Investigación                         |
| **MDIP**         |     | _Mobility Data Interoperability Principles_ (principios de interoperabilidad de datos)  |
| **MOPT**         |     | Ministerio de Obras Públicas y Transportes                                              |
| **ODS**          |     | Objetivos de Desarrollo Sostenible de las Naciones Unidas                               |
| **SIMOVI**       |     | Laboratorio de Sistemas Inteligentes de Movilidad de la Universidad de Costa Rica       |
| **SINPE-TP**     |     | Sistema Nacional de Pago Electrónico para el Transporte Público                         |
| **SITP**         |     | Sistemas Inteligentes de Transporte Público                                             |
| **PII**          |     | _Personal Identifiable Information_ (información de identificación personal)            |

# Ficha del proyecto

<div class="joplin-table-wrapper"><table><tbody><tr><th><p><strong>Nombre del proyecto</strong></p></th><th><p>Desarrollo de la Primera Fase del Sistema Nacional de Información para las Personas Usuarias del Transporte Público de Costa Rica</p></th></tr><tr><td><p><strong>Entidad ejecutora</strong></p></td><td><p>Fundación de la Universidad de Costa Rica para la Investigación (FundaciónUCR), con la ejecución técnica del Laboratorio de Sistemas Inteligentes de Movilidad (SIMOVI) de la Escuela de Ingeniería Eléctrica (EIE) de la Universidad de Costa Rica (UCR)</p></td></tr><tr><td><p><strong>Resultados esperados</strong></p></td><td><ol><li>Gestión de datos del transporte público</li><li>Editor administrativo de datos GTFS</li><li>Sistema de alertas en tiempo real de GTFS</li><li>Soluciones de integración para servicios digitales</li><li>Sitio web oficial del servicio de transporte público</li><li>Identidad visual y señalización del servicio</li><li>Estrategia de educación y promoción</li></ol></td></tr><tr><td><p><strong>Instituciones participantes</strong></p></td><td><ul><li>Consejo de Transporte Público (CTP)</li><li>Autoridad Reguladora de los Servicios Públicos (ARESEP)</li><li>Ministerio de Obras Públicas y Transportes (MOPT)</li><li>Instituto Costarricense de Ferrocarriles (INCOFER)</li></ul></td></tr></tbody></table></div>

# 1\. Antecedentes

Los sistemas inteligentes de transporte público (SITP) integran tecnologías de información y comunicación, sistemas de sensores, plataformas de análisis de datos y redes de comunicación con el objetivo de mejorar la eficiencia, seguridad y sostenibilidad del servicio. Esto gracias a la integración de múltiples fuentes de información en tiempo real y la interacción entre infraestructura, vehículos y personas usuarias, facilitando una gestión dinámica y adaptativa del sistema de transporte público \[1\].

Dentro de los SITP, los _sistemas de información_ son el conjunto de tecnologías y estrategias de comunicación que permiten la divulgación de los datos y la información necesaria para facilitar el uso del servicio de parte de los pasajeros, por medio de múltiples canales físicos y digitales, y durante todos los momentos de un viaje \[2\].

## Sobre la información del transporte público

Un estudio del Laboratorio de Sistemas Inteligentes de Movilidad (SIMOVI) en el 2024 \[3\] encontró una seria deficiencia de la información del transporte público disponible en medios digitales en Costa Rica. El estudio exhaustivo de 372 rutas registradas determinó que solamente un 10% de las rutas tiene una página web evaluada como "aceptable", según criterios estandarizados de disponibilidad de información. La evaluación global asignó una calificación de "mala", "deficiente" o, en algunos pocos casos, "regular" en todos los otros rubros evaluados.

La ausencia de una infraestructura de datos unificada genera múltiples limitaciones para el desarrollo del sistema de transporte público. Por una parte, dificulta la planificación intermodal y el análisis integral del sistema de movilidad \[4\]. Por otra, afecta la experiencia de las personas usuarias al generar incertidumbre sobre rutas, tarifas, tiempos de viaje y conexiones entre servicios \[5\]. Además, limita el desarrollo de soluciones tecnológicas accesibles e interoperables, que provoca duplicaciones de esfuerzos y descoordinación entre instituciones y actores del ecosistema de transporte \[6\].

A nivel mundial, la tendencia es el uso de datos abiertos y estandarizados del transporte público para facilitar la interoperabilidad entre sistemas y fomentar la innovación en aplicaciones tecnológicas de movilidad \[7\]. Una de las especificaciones más utilizadas es GTFS (_General Transit Feed Specification_), un estándar de datos que permite describir la operación del servicio mediante conjuntos estructurados de información sobre rutas, horarios, paradas y tarifas, entre otros \[8\]. Este formato ha permitido la integración de servicios de transporte público en aplicaciones de planificación de viajes como Google Maps o Moovit, así como el desarrollo de herramientas de análisis de datos utilizadas por autoridades reguladoras, operadores e instituciones académicas \[9\].

## Desarrollo del sistema nacional de información del transporte público

La cooperación internacional alemana realizó en 2025 un diagnóstico técnico, institucional y comercial sobre el estado de los datos del transporte público en Costa Rica, con especial énfasis en el uso de GTFS. Mediante entrevistas con instituciones clave del sector, como el CTP y la ARESEP, quedó claro que ambas entidades disponen de la información relevante sobre rutas, concesiones y tarifas para la construcción de GTFS, pero estos datos no están estructurados en formato GTFS ni integrados dentro de una arquitectura común y, por lo tanto, no son fácilmente accesibles para el público.

Asimismo, según entrevistas de SIMOVI con personal de las instituciones responsables, estas entidades actualmente no cuentan con las capacidades técnicas ni con los recursos humanos necesarios para realizar de forma sostenida la conversión, consolidación y mantenimiento de estos datos.

A partir del diagnóstico mencionado anteriormente fue definida una hoja de ruta para el desarrollo de un sistema nacional de información del transporte público, la cual fue validada por el Comité Coordinador del sistema de pago electrónico SINPE-TP. Posteriormente, el Comité Director aprobó incluir el tema de información al usuario como parte de su agenda estratégica. Este respaldo institucional resulta clave para el desarrollo del sistema, ya que permite articular la gobernanza entre las principales entidades del sector, incluyendo la ARESEP, el CTP, el INCOFER y otros actores públicos relevantes. Además, permite aprovechar la estructura institucional creada para el desarrollo del sistema de recaudo electrónico, replicando un modelo de coordinación interinstitucional que ya ha demostrado ser exitoso en el caso de SINPE-TP.

## Trabajo académico en datos de movilidad

La Universidad de Costa Rica desarrolla proyectos de investigación en esta línea temática como resultado del interés creciente en los sistemas inteligentes de transporte público y en el análisis de datos de movilidad urbana. Estas iniciativas han contribuido al desarrollo de capacidades académicas orientadas al estudio de tecnologías y metodologías para la adquisición, integración y análisis de datos.

El equipo de SIMOVI ha publicado varios artículos de investigación ofreciendo un diagnóstico de la situación del país en este tema \[10\]\[11\]\[12\], ha realizado propuestas orientadoras para el diseño de una arquitectura tecnológica basada en las mejores prácticas internacionales, y desarrolla sistemas informáticos para su implementación, como, por ejemplo, **\_b_UCR**, el plan piloto del bus interno del campus universitario de la UCR, el primero de su tipo en Centroamérica.

Estos esfuerzos de investigación y desarrollo han reunido varias disciplinas dentro y fuera de la ingeniería, ofreciendo una visión integral que está plasmada en los componentes propuestos en este proyecto de amplios alcances.

# 2\. Descripción del proyecto

La finalidad de este proyecto es institucionalizar la gestión de datos, crear infraestructura digital interoperable y ordenar la identidad pública del sistema de información del transporte público de Costa Rica. Para esto, el proyecto plantea un abordaje integral enfocado en la recolección y publicación de datos y también en la habilitación de plataformas tecnológicas para el mantenimiento y la explotación de estos datos en un ecosistema digital abierto. Esto junto con la consolidación de las estrategias, canales y materiales necesarios para una comunicación eficaz y coherente con las personas usuarias del servicio de transporte público.

El proyecto está dividido en los siguientes siete componentes:

|        | **Nombre**                                           | **Reseña**                           |
| ------ | ---------------------------------------------------- | ------------------------------------ |
| **C1** | Gestión de datos del transporte público              | Infraestructura de datos             |
| **C2** | Editor administrativo de datos GTFS                  | Sistema de edición de datos          |
| **C3** | Sistema de alertas en tiempo real de GTFS            | Eventos operativos                   |
| **C4** | Soluciones de integración para servicios digitales   | Interoperabilidad tecnológica        |
| **C5** | Sitio web oficial del servicio de transporte público | Interfaz pública                     |
| **C6** | Identidad visual y señalización del servicio         | Comunicación visual física y digital |
| **C7** | Estrategia de educación y promoción                  | Comunicación y relaciones públicas   |

De estos siete componentes surgen 21 resultados esperados del proyecto, orientados a sistemas de software, documentación técnica, propuestas de actualización y gobernanza del sistema y sistemas de comunicación visual.

Al finalizar el proyecto, el sistema de información del transporte público del país tendrá una modernización sustancial y altamente visible, con la expectativa de influir positivamente en el aumento del uso del transporte público, en la mejoría de la satisfacción de las personas con el servicio y en el aumento de la transparencia operativa.

# 3\. Objetivos

## Objetivo general

Modernizar el sistema de información del transporte público de Costa Rica mediante la creación de una infraestructura institucional, digital y comunicacional para la gestión estandarizada de los datos oficiales, la interoperabilidad con nuevos servicios tecnológicos y la interacción eficaz con las personas usuarias, con el fin de promover el uso del transporte público, mejorar la satisfacción con el servicio y fortalecer la transparencia.

## Objetivos específicos

1. Diseñar e implementar la infraestructura institucional y digital para la gestión de los datos oficiales del transporte público, mediante la adopción de los estándares GTFS _Schedule_ y GTFS _Realtime Alerts_ y el desarrollo de un modelo institucional de gobernanza de datos y sistemas tecnológicos, con el fin de asegurar la calidad, trazabilidad y actualización continua de los datos y la determinación de las responsabilidades institucionales.
2. Diseñar e implementar la plataforma digital del sistema de información del transporte público para proveer el acceso público a la información oficial mediante un sitio web institucional y la habilitación de la interoperabilidad digital con terceros a través de interfaces API unificadas de múltiples formatos y capacidades, con el fin de mejorar la experiencia de las personas usuarias y fortalecer la integración tecnológica del sector.
3. Diseñar el sistema integral de identidad y comunicación del transporte público, para asegurar la coherencia entre los datos oficiales, la nomenclatura pública del servicio, la señalización física, la identidad visual y el mensaje de los canales institucionales, con el fin de facilitar el uso del transporte público y la adopción informada de los servicios digitales.

# 4\. Componentes del proyecto

El proyecto está estructurado en siete componentes, con un total de 21 resultados esperados. A continuación, está la descripción de cada componente junto con el detalle de actividades y resultados.

## C1. Gestión de datos del transporte público

Este componente establece la infraestructura institucional para la recopilación, estructuración, validación y publicación de los datos oficiales del servicio de transporte público mediante el estándar GTFS (_General Transit Feed Specification_). Su propósito es consolidar en un único conjunto de datos coherente la información proveniente de las distintas instituciones responsables del sistema, garantizando su calidad, trazabilidad y disponibilidad pública.

Para ello se realiza un proceso de revisión y validación de las bases de datos existentes en las instituciones del sector, principalmente CTP, INCOFER y ARESEP. A partir de estas fuentes se construye el conjunto de datos GTFS _Schedule_, que describe de forma estructurada la operación del servicio de transporte público, incluyendo agencias operadoras, rutas, paradas, recorridos, horarios y tarifas.

El componente también establece el proceso institucional para la actualización y validación continua de los datos oficiales, definiendo roles, responsabilidades y mecanismos de coordinación entre las instituciones involucradas. Este modelo de gobernanza permite asegurar la sostenibilidad del sistema en el tiempo y la coherencia entre los datos publicados y la operación real del servicio.

Los datos publicados siguen estándares internacionales de interoperabilidad y se alinean con los principios FAIR (_Fáciles de encontrar_, _Accesibles_, _Interoperables_, _Reutilizables_) y con las recomendaciones de interoperabilidad de datos de movilidad (MDIP, _Mobility Data Interoperability Principles_). No se recopila ni publica información de identificación personal (PII).

El conjunto de datos GTFS _Schedule_ publicado incluye los archivos principales definidos por la especificación del estándar, entre ellos:

- agency.txt
- stops.txt
- routes.txt
- trips.txt
- stop_times.txt
- calendar.txt
- calendar_dates.txt
- shapes.txt
- frequencies.txt
- feed_info.txt
- attributions.txt

Además, se incluye la especificación de tarifas mediante GTFS _Fares v2_, que permite describir estructuras tarifarias complejas.

El conjunto de datos puede incorporar tablas auxiliares adicionales compatibles con el estándar GTFS para apoyar herramientas digitales y procesos computacionales del sistema, tales como:

- shapes.geojson (trayectorias georreferenciadas con metadatos aumentados)
- route_stops.txt (secuencias usuales de paradas por cada ruta)
- trip_durations.txt (estimaciones heurísticas de la duración de los viajes)

Como resultado, el componente produce el conjunto oficial de datos GTFS _Schedule_ del sistema de transporte público de Costa Rica, su documentación técnica y la propuesta de un modelo institucional de gobernanza de los datos y sistemas tecnológicos asociados.

### Actividades

| **Código** | **Nombre**                                                                            | **Descripción**                                                                                                                                                                                                                                                                                                       |
| ---------- | ------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| C1A1       | **Coordinación con instituciones**                                                    | Coordinación de sesiones de trabajo con CTP, INCOFER y ARESEP para comprender la estructura actual de los datos disponibles y los procesos institucionales asociados a su gestión.                                                                                                                                    |
| C1A2       | **Análisis jurídico e institucional para la gobernanza de datos**                     | Análisis del marco normativo vigente, las competencias institucionales y la comparación de buenas prácticas, con el fin de definir los criterios y lineamientos para la formulación del modelo institucional de gobernanza de datos oficiales y sistemas tecnológicos del transporte público.                         |
| C1A3       | **Revisión de bases de datos**                                                        | Revisión de las bases de datos existentes en el CTP y ARESEP, con el fin de adaptarlas como un conjunto de datos coherente y técnicamente compatible con el estándar GTFS Schedule y los sistemas desarrollados en este proyecto.                                                                                     |
| C1A4       | **Validación de datos fuente**                                                        | Análisis de la consistencia, integridad y completitud de los datos, identificación de vacíos o duplicidades, y aplicación de procesos de normalización con los criterios de validación apropiados, incluyendo la precisión geoespacial. Toma de decisiones como la información de contacto de cada agencia operadora. |
| C1A5       | **Construcción de GTFS Schedule**                                                     | Creación de los archivos de GTFS _Schedule_ a partir de los datos disponibles y los algoritmos desarrollados y publicación preliminar para revisión institucional de al menos el 20% de las rutas nacionales.                                                                                                         |
| C1A6       | **Especificación de tarifas**                                                         | Implementación inicial de GTFS _Fares v2_, que habilita la especificación de las opciones multitarifarias, como tarifas por distancia, grupos demográficos y otros esquemas complejos.                                                                                                                                |
| C1A7       | **Validación de GTFS Schedule**                                                       | Validación del conjunto de datos (_dataset_) GTFS _Schedule_ con herramientas de verificación oficiales, previo a cada publicación.                                                                                                                                                                                   |
| C1A8       | **Traducción de textos**                                                              | Traducción automatizada al inglés de los campos de texto relevantes (como la descripción de rutas y paradas, entre otros).                                                                                                                                                                                            |
| C1A9       | **Publicación oficial de GTFS Schedule**                                              | Publicación del conjunto de datos (_dataset_) con todas las rutas nacionales (salvo problemas específicos) en un sitio oficial para consumo de aplicaciones de terceros.                                                                                                                                              |
| C1A10      | **Publicación en plataformas de GTFS**                                                | Negociación con plataformas de planificación de viajes multimodales, como Google Maps, Moovit, Transit y otras, para su publicación oficial.                                                                                                                                                                          |
| C1A11      | **Elaboración de manual de uso**                                                      | Elaboración de un manual de uso y un registro de versiones que permita la trazabilidad de futuras actualizaciones.                                                                                                                                                                                                    |
| C1A12      | **Diseño del proceso institucional de actualización y validación de datos oficiales** | Diseño del flujo institucional para la actualización, validación y aprobación de los datos oficiales de GTFS, definiendo roles, responsabilidades, criterios técnicos y mecanismos de trazabilidad que garanticen la oficialidad y consistencia de la información publicada.                                          |

### Resultados esperados

| **Código** | **Nombre**                                                     | **Descripción**                                                                                                                                                                                                                                                             |
| ---------- | -------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| C1P1       | **Documentación de datos GTFS _Schedule_ y _Realtime Alerts_** | Documentación técnica del conjunto de datos GTFS _Schedule_, que incluye la descripción de campos relevantes, los criterios y mecanismos de creación de los datos, registro de versiones y lineamientos para el uso por terceros.                                           |
| C1P2       | **Publicación de datos GTFS Schedule**                         | Conjunto de datos GTFS _Schedule_ validado y versionado, publicado como un archivo comprimido (ZIP) en una URL oficial de acceso público, que constituye la fuente autorizada para el consumo por parte de aplicaciones y servicios de información de transporte público.   |
| C1P3       | **Modelo de gobernanza de datos y sistemas tecnológicos**      | Propuesta formal del modelo institucional de gobernanza de datos y sistemas tecnológicos que establece responsabilidades institucionales, procesos de actualización y validación, y mecanismos de coordinación para garantizar la sostenibilidad y continuidad del sistema. |

## C2. Editor de datos GTFS

Este componente establece la plataforma institucional para la creación, edición, validación y publicación de los datos oficiales del transporte público en el formato GTFS _Schedule_. Su propósito es garantizar que los datos del sistema puedan ser actualizados de forma estructurada, trazable y sostenible por las instituciones responsables del servicio, en un flujo unificado de publicación.

El estándar GTFS _Schedule_ describe el servicio mediante múltiples conjuntos de datos interrelacionados que requieren validaciones estrictas de consistencia. Debido a esta complejidad, la edición manual de los datos resulta impráctica para un sistema de transporte público de gran escala. Por lo anterior, este componente desarrolla una herramienta especializada que permite gestionar los datos mediante una interfaz gráfica, con soporte de validación automática, flujos de aprobación institucional y registro histórico de cambios.

El editor se integra con fuentes de datos institucionales relevantes y con una base de datos especializada para la gestión versionada de la información. Además, incorpora herramientas de asistencia para la definición y validación de tiempos programados de viaje (tabla stop_times.txt), uno de los elementos más críticos del estándar GTFS.

La plataforma constituye el entorno institucional donde se gestionan las actualizaciones del servicio y desde el cual se publican los datos oficiales utilizados por las distintas plataformas de información al usuario y servicios digitales, tales como el sitio web oficial, plataformas de planificación de viajes y aplicaciones de terceros.

Como resultado, el componente produce la base de datos especializada para la gestión de GTFS, el editor web institucional de los datos del sistema y la documentación técnica y operativa para su uso y mantenimiento.

### Actividades

| **Código** | **Nombre**                                                         | **Descripción**                                                                                                                                                                                                                                                                                  |
| ---------- | ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| C2A1       | **Integración de bases de datos**                                  | Integración controlada con fuentes de datos institucionales relevantes, para facilitar el uso y verificación de información en el editor GTFS.                                                                                                                                                   |
| C2A2       | **Base de datos del editor**                                       | Diseño e implementación de la base de datos del editor GTFS, optimizada para la gestión estructurada y versionada de datos del estándar GTFS _Schedule_.                                                                                                                                         |
| C2A3       | **Validación y reglas de aprobación**                              | Establecimiento de los criterios de validación y las reglas de aprobación previo a la actualización de GTFS _Schedule_.                                                                                                                                                                          |
| C2A4       | **Creación de herramienta para determinación de tiempos de viaje** | Herramientas de asistencia para la definición y validación de tiempos programados en la tabla stop_times.txt, basadas en reglas operativas y métodos heurísticos.                                                                                                                                |
| C2A5       | **Desarrollo del editor GTFS**                                     | Diseño e implementación de una herramienta web para la creación, edición, validación y versionado de datos GTFS Schedule, con verificación de consistencia y trazabilidad de cambios.                                                                                                            |
| C2A6       | **Capacitación**                                                   | Capacitación inicial y acompañamiento al personal del CTP en el uso del editor GTFS y en los procesos de actualización de datos. El acompañamiento tendrá una duración mínima de un mes desde su entrega formal y estará a cargo del Laboratorio de Sistemas Inteligentes de Movilidad (SIMOVI). |

### Resultados esperados

| **Código** | **Nombre**                                           | **Descripción**                                                                                                                                                                                                          |
| ---------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| C2P1       | **Base de datos especializada para GTFS**            | Base de datos que da soporte a la edición y el almacenamiento histórico de GTFS, optimizada para datos geoespaciales, búsquedas semánticas y análisis de series temporales.                                              |
| C2P2       | **Editor web administrativo de GTFS Schedule**       | Plataforma web institucional para la creación, edición, validación y versionado de los datos oficiales de GTFS _Schedule_, que incorpora reglas de consistencia, flujos de aprobación y trazabilidad de cambios.         |
| C2P3       | **Documentación y manual operativo del editor GTFS** | Documentación técnica y operativa del editor GTFS, publicada en un sitio web, que describe su arquitectura general, reglas de validación, flujos de aprobación y lineamientos para su uso y mantenimiento institucional. |

## C3. Sistema de alertas en tiempo real de GTFS

Este componente establece el sistema institucional de publicación de alertas operativas del transporte público mediante el estándar GTFS _Realtime Alerts_. Su propósito es complementar la información estructurada de GTFS _Schedule_ con notificaciones sobre alteraciones temporales del servicio, permitiendo mantener la confiabilidad de los datos publicados ante disrupciones del servicio y mejorar la comunicación con las personas usuarias.

Las alertas operativas permiten informar cambios relevantes del servicio, como suspensiones temporales, desvíos, reducciones de servicio o modificaciones causadas por eventos especiales, emergencias u otras situaciones operativas. Aunque estas alertas ocurren con menor frecuencia, tienen un impacto significativo en la experiencia de las personas usuarias.

Este componente define los tipos de alertas soportadas, su relación con los elementos de GTFS _Schedule_, las reglas de publicación y validación, y los roles institucionales autorizados para su gestión. Las alertas se gestionan mediante una plataforma institucional integrada con el editor GTFS del componente C2 y se distribuyen automáticamente a todas las plataformas que consumen los datos oficiales del sistema.

Como resultado, el componente produce el sistema institucional de gestión de alertas operativas del transporte público y la documentación técnica y operativa que regula su uso.

### Actividades

| **Código** | **Nombre**                   | **Descripción**                                                                                                                                                                                         |
| ---------- | ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| C3A1       | **Investigación preliminar** | Coordinación de sesiones con CTP e INCOFER para conocer y clasificar las disrupciones recurrentes y aleatorias que causan modificaciones del servicio.                                                  |
| C3A2       | **Modelado de las alertas**  | Definición de los tipos de alertas operativas soportadas, su relación con los elementos de GTFS _Schedule_, y el ciclo de vida de creación, vigencia, expiración y registro histórico en base de datos. |
| C3A3       | **Reglas de publicación**    | Creación de reglas de publicación y validación de alertas en el sistema, según tipología, duración temporal, roles autorizados y otros criterios.                                                       |
| C3A4       | **Integración con editor**   | Integración con el editor GTFS para la publicación de alertas validadas con los datos oficiales vigentes.                                                                                               |

### Resultados esperados

| **Código** | **Nombre**                                             | **Descripción**                                                                                                                                                                                                                            |
| ---------- | ------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| C3P1       | **Documentación y lineamientos de alertas operativas** | Documentación técnica y operativa del sistema de alertas, que describe los tipos de alertas soportadas, su relación con GTFS _Schedule_, las reglas de validación y validez temporal y los roles de publicación.                           |
| C3P2       | **Sistema web de gestión de alertas operativas**       | Plataforma web institucional para la creación, validación y publicación de alertas operativas del servicio de transporte público, basada en GTFS _Realtime Alerts_ y sujeta a reglas de publicación y de permisos y roles administrativos. |

## C4. Soluciones de integración para servicios digitales

Este componente tiene el propósito de establecer la plataforma de interoperabilidad digital de los datos del sistema de transporte público, permitiendo su integración con múltiples servicios tecnológicos desarrollados por instituciones públicas, empresas privadas, desarrolladores independientes y otras organizaciones.

Para ello se diseña e implementa una arquitectura de integración que actúa como una interfaz unificada del sistema de información del transporte público. Esta arquitectura ofrece distintos mecanismos de acceso e interacción con los datos oficiales, incluyendo interfaces para consulta de datos estructurados, transmisión de información en tiempo real, consultas semánticas y contextuales sobre el sistema compatibles con herramientas de inteligencia artificial, y acceso a servicios computacionales que procesan los datos oficiales.

Estas capacidades permiten que terceros desarrollen aplicaciones, plataformas de análisis, servicios digitales para usuarios y otras herramientas tecnológicas utilizando la información oficial del sistema de transporte público, habilitando un nuevo mercado de servicios y productos tecnológicos.

Como resultado, el componente produce un conjunto de interfaces programáticas, servicios de interoperabilidad y recursos técnicos que conforman la plataforma de integración de datos abiertos del transporte público, junto con su documentación y portal para desarrolladores.

### Actividades

| **Código** | **Nombre**                                                                   | **Descripción**                                                                                                                                                                                |
| ---------- | ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| C4A1       | **Diseño de arquitectura de integración tecnológica**                        | Definición de la arquitectura general del sistema de integración, incluyendo modelo de API unificada, versionado, autenticación, control de acceso, monitoreo y gobernanza técnica.            |
| C4A2       | **Investigación y selección de estándares de interoperabilidad**             | Análisis y determinación de estándares y mecanismos de integración apropiados para el ecosistema digital del transporte público.                                                               |
| C4A3       | **Diseño e implementación de interfaces de acceso a datos estructurados**    | Desarrollo de interfaces de consulta y extracción de datos oficiales mediante modelos de petición-respuesta u otros mecanismos equivalentes.                                                   |
| C4A4       | **Diseño e implementación de interfaces de datos en tiempo real y eventos**  | Desarrollo de mecanismos de transmisión de datos dinámicos y eventos mediante modelos de conexión persistente, publicación/suscripción u otros equivalentes.                                   |
| C4A5       | **Diseño e implementación de interfaces de consulta semántica y contextual** | Desarrollo de servicios que permitan consultas avanzadas y contextuales sobre los datos oficiales, incluyendo modelos basados en grafos o integración con sistemas de inteligencia artificial. |
| C4A6       | **Diseño e implementación de interfaces de servicios computacionales**       | Desarrollo de servicios de procesamiento y cálculo sobre los datos oficiales, tales como motores de planificación de viajes u otros servicios derivados.                                       |
| C4A7       | **Documentación y portal para desarrolladores**                              | Elaboración de documentación técnica estandarizada y habilitación de un portal para desarrolladores que facilite el uso e integración con las interfaces del sistema.                          |
| C4A8       | **Pruebas de interoperabilidad y validación**                                | Realización de pruebas técnicas con actores externos para validar compatibilidad, desempeño y facilidad de integración.                                                                        |

### Resultados esperados

| **Código** | **Nombre**                                          | **Descripción**                                                                                                                                                                                                                                          |
| ---------- | --------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| C4P1       | **Interfaz de acceso a datos estructurados**        | Conjunto de interfaces programáticas que permiten la consulta y extracción de datos oficiales del transporte público mediante mecanismos estandarizados de acceso, con control de versiones, autenticación y disponibilidad pública.                     |
| C4P2       | **Interfaz de datos en tiempo real y eventos**      | Infraestructura de integración que permite la transmisión y suscripción a datos dinámicos y eventos del sistema de transporte público, asegurando actualización oportuna e interoperabilidad.                                                            |
| C4P3       | **Interfaz de consultas semánticas y contextuales** | Servicios de consulta avanzada que permiten relacionar e interpretar los datos oficiales mediante modelos semánticos o contextuales, facilitando integraciones complejas y aplicaciones basadas en inteligencia artificial u otros sistemas de análisis. |
| C4P4       | **Interfaz de servicios computacionales**           | Servicios programáticos que exponen capacidades de procesamiento sobre los datos oficiales, tales como cálculo de rutas u otros servicios derivados, disponibles para integración por terceros bajo esquemas definidos de acceso y uso.                  |
| C4P5       | **Documentación y portal para desarrolladores**     | Conjunto de recursos técnicos y documentales que describen las interfaces disponibles, sus mecanismos de uso, ejemplos de integración, políticas de acceso y lineamientos de interoperabilidad para el ecosistema digital.                               |

## C5. Sitio web oficial del servicio de transporte público

Este componente tiene el propósito de establecer el sitio web oficial del sistema de transporte público de Costa Rica como el principal canal público de acceso a la información del servicio. El sitio web permite maximizar la difusión de los datos oficiales del sistema generados en el componente C1 y facilitar su comprensión por parte de las personas usuarias y la ciudadanía.

La plataforma se alimenta directamente de los datos oficiales publicados mediante los estándares GTFS _Schedule_ y GTFS _Realtime Alerts_, garantizando que la información presentada sea consistente con los datos utilizados por aplicaciones externas como Google Maps y cualquier otro servicio digital.

El sitio web constituye la interfaz pública principal entre el sistema de información del transporte público y sus personas usuarias. En él se presentan de forma clara y accesible los horarios, recorridos, paradas, alertas del servicio y otros contenidos institucionales relevantes para la planificación y uso del transporte público.

El diseño del sitio sigue los principios de desarrollo de SIMOVI: un enfoque nativo digital e integrado con el ecosistema de servicios del sistema, optimizado para dispositivos móviles, alineado con estándares de accesibilidad y diseñado para facilitar la difusión de la información mediante múltiples canales digitales.

Como resultado, el componente produce el sitio web oficial del transporte público y una interfaz administrativa para la gestión institucional de sus contenidos.

### Actividades

| **Código** | **Nombre**                           | **Descripción**                                                                                                                                                                      |
| ---------- | ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| C5A1       | **Referentes internacionales**       | Investigación de sitios web referentes internacionales (_benchmark_) para alinear las expectativas de los usuarios con buenas prácticas globales.                                    |
| C5A2       | **Criterios de diseño y aprobación** | Recopilación de criterios de diseño del sitio en términos de accesibilidad, usabilidad, normatividad relevante y otros factores.                                                     |
| C5A3       | **Arquitectura de contenidos**       | Recopilación y estructuración de la información institucional y los datos del servicio que deben ser publicados en el sitio, para el establecimiento de una política de información. |
| C5A4       | **Desarrollo**                       | Diseño e implementación del sitio web con tecnologías modernas de _frontend_ y _backend_.                                                                                            |
| C5A5       | **Pruebas piloto**                   | Pruebas piloto con usuarios del servicio para validar los criterios de diseño y aprobación.                                                                                          |
| C5A6       | **Despliegue**                       | Implementación en servidores y pruebas técnicas de desempeño y seguridad.                                                                                                            |

### Resultados esperados

| **Código** | **Nombre**                                                | **Descripción**                                                                                                                                                                                                                                                          |
| ---------- | --------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| C5P1       | **Sitio web oficial del transporte público**              | Plataforma web pública que presenta información oficial del servicio de transporte público, construida a partir de datos GTFS y contenidos institucionales, orientada a las personas usuarias y a la ciudadanía y publicada con nuevas funcionalidades de forma gradual. |
| C5P2       | **Interfaz administrativa para la gestión de contenidos** | Sistema de gestión de contenidos para la edición y publicación de información institucional y contenido editorial del sitio web, con control de roles y permisos administrativos.                                                                                        |

## C6. Identidad visual y señalización del servicio

Este componente tiene el propósito de diseñar un sistema coherente de nomenclatura pública, identidad visual y señalización física del transporte público, alineado con los datos oficiales y los servicios digitales del sistema. Su objetivo es facilitar la navegación del servicio por parte de las personas usuarias, integrando de forma consistente los entornos físicos y digitales en los que se comunica la información del transporte público.

Para ello se realiza un diagnóstico de la nomenclatura y señalización existentes, el análisis de buenas prácticas internacionales y el diseño de una propuesta de nomenclatura pública optimizada para coherencia, claridad y escalabilidad. El componente también incluye el diseño del sistema de identidad visual del servicio y la definición de estándares técnicos para su aplicación en señalización, materiales gráficos, sitios web, redes sociales y otros canales de comunicación institucional.

Como resultado, el componente produce una propuesta de actualización de la nomenclatura pública del sistema, manuales de identidad visual y señalización, lineamientos técnicos para la implementación gradual de la nueva señalética y un generador automático de rotulación basado en los datos oficiales del sistema.

### Actividades

| **Código** | **Nombre**                                      | **Descripción**                                                                                                     |
| ---------- | ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| C6A1       | **Diagnóstico de nomenclatura**                 | Estudio y diagnóstico de la nomenclatura pública actual y sus limitaciones para uso digital y físico.               |
| C6A2       | **Análisis de señalización**                    | Análisis de la señalización existente y detección de inconsistencias entre soportes físicos y digitales.            |
| C6A3       | **Investigación de referentes internacionales** | Revisión de buenas prácticas internacionales en nomenclatura y señalética de transporte público.                    |
| C6A4       | **Desarrollo de propuesta de nomenclatura**     | Diseño de una propuesta de nueva nomenclatura pública optimizada para coherencia y escalabilidad.                   |
| C6A5       | **Desarrollo de la identidad visual**           | Diseño del sistema de identidad visual del servicio.                                                                |
| C6A6       | **Elaboración del estándar técnico**            | Definición del estándar técnico de señalización.                                                                    |
| C6A7       | **Validación de propuestas**                    | Validación de la propuesta de nomenclatura y señalización con instituciones y personas usuarias.                    |
| C6A8       | **Desarrollo de editor de señalización**        | Desarrollo de un generador automático de rotulación basado en el sistema de identidad visual y los datos oficiales. |

### Resultados esperados

| **Código** | **Nombre**                               | **Descripción**                                                                              |
| ---------- | ---------------------------------------- | -------------------------------------------------------------------------------------------- |
| C6P1       | **Revisión de nomenclatura**             | Documento técnico con una propuesta de actualización de la nomenclatura pública del sistema. |
| C6P2       | **Manual de comunicación visual**        | Manual técnico de identidad visual y señalización del servicio.                              |
| C6P3       | **Manual técnico de señalización**       | Recomendaciones para la implementación gradual de la nueva nomenclatura y señalética.        |
| C6P4       | **Generador automático de señalización** | Editor de señalética para generación estandarizada basada en datos oficiales GTFS.           |

## C7. Estrategia de educación y promoción

Este componente tiene tres propósitos principales: promover la alfabetización digital del transporte público, facilitar la adopción de los nuevos servicios digitales y asegurar la coherencia institucional del mensaje sobre el sistema de transporte público.

Para ello desarrolla un conjunto de actividades orientadas a la definición de la estrategia de comunicación, la identificación de públicos y mensajes, la elaboración de lineamientos institucionales, el desarrollo de materiales educativos y recursos de comunicación, y la planificación de acciones de difusión y métricas de evaluación.

Como resultado, el componente produce una estrategia y lineamientos de comunicación del sistema y un portafolio institucional de materiales de comunicación orientados a promover el uso de los servicios digitales y los canales oficiales de información.

### Actividades

| **Código** | **Nombre**                                                                           | **Descripción**                                                                                                                                                                                                                                                                                                                                                                                                                          |
| ---------- | ------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| C7A1       | **Diagnóstico e identificación de públicos y mensajes**                              | Identificación de los públicos meta del sistema y definición de los mensajes institucionales adecuados para cada grupo, incluyendo revisión documental, mapeo de públicos, identificación de medios e investigación de campo con los públicos de interés.                                                                                                                                                                                |
| C7A2       | **Diseño de la estrategia de comunicación**                                          | Definición de la estrategia institucional de comunicación y educación pública para la difusión de los nuevos servicios digitales y datos oficiales del sistema de transporte público.                                                                                                                                                                                                                                                    |
| C7A3       | **Desarrollo del manual de lineamientos de comunicación y portafolio institucional** | Elaboración de un manual básico de comunicación institucional que establezca criterios de lenguaje, estilo, uso de identidad visual y lineamientos para la divulgación de información del sistema, según los hallazgos del diagnóstico de comunicación. Incluye la creación de un portafolio institucional de comunicación con plantillas, elementos gráficos y recursos reutilizables para la producción de materiales y publicaciones. |
| C7A4       | **Desarrollo de materiales educativos**                                              | Diseño y producción de materiales educativos e informativos que faciliten el uso de los servicios digitales, los datos abiertos y las herramientas de información al usuario.                                                                                                                                                                                                                                                            |
| C7A5       | **Desarrollo del plan de medios**                                                    | Definición de la estrategia de difusión en medios masivos y redes sociales para promover el uso de los nuevos servicios digitales y canales oficiales de información.                                                                                                                                                                                                                                                                    |
| C7A6       | **Indicadores de evaluación**                                                        | Definición de indicadores y métricas para evaluar el alcance, impacto y adopción de los servicios digitales y las acciones de comunicación.                                                                                                                                                                                                                                                                                              |
| C7A7       | **Desarrollo del protocolo de crisis**                                               | Definición de los posibles escenarios críticos y establecimiento de acciones, roles y mensajes de contención.                                                                                                                                                                                                                                                                                                                            |

### Resultados esperados

| **Código** | **Nombre**                                    | **Descripción**                                                                                                                                                                                                                                                                                                                                |
| ---------- | --------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| C7P1       | **Estrategia y lineamientos de comunicación** | Documento institucional que define la estrategia de comunicación y educación pública del sistema de transporte público, incluyendo la identificación de públicos meta, los mensajes institucionales, la gestión de crisis, los lineamientos de comunicación y los criterios para la difusión de los servicios digitales y los datos oficiales. |
| C7P2       | **Portafolio institucional de comunicación**  | Conjunto de materiales educativos, informativos y recursos gráficos reutilizables (incluyendo plantillas, guías y piezas de difusión) diseñados para apoyar la comunicación institucional y promover el uso de los servicios digitales y los canales oficiales de información del sistema.                                                     |

## Lista completa de resultados esperados

| **Código** | **Nombre**                                            | **Tipo de resultado**                 |
| ---------- | ----------------------------------------------------- | ------------------------------------- |
| C1P1       | Documentación de datos GTFS _Schedule_ y _Alerts_     | Sitio web estático (público)          |
| C1P2       | Publicación de datos GTFS _Schedule_                  | Archivo ZIP (público)                 |
| C1P3       | Gobernanza de datos y sistemas tecnológicos           | Documento (reporte interno)           |
| C2P1       | Base de datos especializada para GTFS                 | Base de datos                         |
| C2P2       | Editor web administrativo de GTFS _Schedule_          | Interfaz web administrativa (interna) |
| C2P3       | Documentación y manual operativo del editor GTFS      | Sitio web estático (público)          |
| C3P1       | Documentación y lineamientos de alertas operativas    | Sitio web estático (público)          |
| C3P2       | Sistema web de gestión de alertas operativas          | Interfaz web administrativa (interna) |
| C4P1       | Interfaz de acceso a datos estructurados              | Interfaz programación aplicaciones    |
| C4P2       | Interfaz de datos en tiempo real y eventos            | Interfaz programación aplicaciones    |
| C4P3       | Interfaz de consultas semánticas y contextuales       | Interfaz programación aplicaciones    |
| C4P4       | Interfaz de servicios computacionales                 | Interfaz programación aplicaciones    |
| C4P5       | Documentación y portal para desarrolladores           | Sitio web estático (público)          |
| C5P1       | Sitio web oficial del transporte público              | Sitio web interactivo (público)       |
| C5P2       | Interfaz administrativa para la gestión de contenidos | Interfaz web administrativa (interna) |
| C6P1       | Revisión de nomenclatura                              | Documento (reporte interno)           |
| C6P2       | Manual de comunicación visual                         | Sitio web estático                    |
| C6P3       | Manual técnico de señalización                        | Sitio web estático                    |
| C6P4       | Generador automático de señalización                  | Interfaz de línea de comandos         |
| C7P1       | Estrategia y lineamientos de comunicación             | Sitio web estático                    |
| C7P2       | Portafolio institucional de comunicación              | Sitio web estático                    |
| INF1       | Informes bimestrales                                  | Documentos (reportes internos)        |
| INF2       | Informes semestrales                                  | Documentos (reportes internos)        |
| INF3       | Informe final del proyecto                            | Documento (reporte interno)           |

# 5. Metodología de desarrollo

Este es un proyecto de desarrollo de software, escritura de documentación técnica y operativa y creación de material visual que, por sus características, necesita de los siguientes recursos humanos, informáticos y complementarios, junto con los datos, licencias de uso y medidas de seguridad de la información y ciberseguridad detalladas a continuación.

## Recursos humanos

La recopilación de datos, el desarrollo de software especializado, la redacción de recomendaciones institucionales, la creación de documentación técnica, el diseño de sistemas de comunicación visual y la creación de la estrategia de relaciones públicas, entre otras actividades vinculadas con los resultados esperados, requieren de la participación de los siguientes perfiles laborales:

| **Código** | **Área técnica**                                          | **Jornada** | **Meses** | **Perfil**           | **Componentes**            |
| ---------- | --------------------------------------------------------- | ----------- | --------- | -------------------- | -------------------------- |
| **RH1**    | Sistemas inteligentes de transporte público (coordinador) | 1/2         | 16        | Profesor UCR         | C1, C2, C3, C4, C5, C6, C7 |
| **RH2**    | Ingeniería de transporte y estadística espacial           | 1/32        | 15        | Profesor UCR         | C1, C2, C3, C4, C5         |
| **RH3**    | Análisis de datos e inteligencia artificial               | 1/32        | 15        | Profesor UCR         | C1, C2, C3, C4, C5         |
| **RH4**    | Diseño de servicios y comunicación visual                 | 1/8         | 13        | Profesor UCR         | C6, C7                     |
| **RH5**    | Desarrollo informático                                    | 1           | 13        | Profesional junior   | C1, C2, C3, C4, C5, C6     |
| **RH6**    | Desarrollo informático                                    | 1           | 12        | Profesional junior   | C1, C2, C3, C4, C5         |
| **RH7**    | Desarrollo informático                                    | 1           | 11        | Profesional junior   | C1, C2, C3, C4             |
| **RH8**    | Comunicación / RRPP                                       | 3/32        | 13        | Profesional junior   | C6, C7                     |
| **RH9**    | Ingeniería eléctrica                                      | 1/4         | 8         | Estudiante asistente | C1, C2, C3, C4, C5         |
| **RH10**   | Diseño gráfico                                            | 1/4         | 8         | Estudiante asistente | C6                         |
| **RH11**   | Derecho                                                   | 1/8         | 4         | Estudiante asistente | C1                         |
| **RH12**   | Comunicación colectiva                                    | 1/8         | 4         | Estudiante asistente | C7                         |

La organización del equipo está descrita en el diagrama a continuación.

### Descripción de los roles

La persona coordinadora (**RH1**) actúa como responsable administrativo y como desarrollador principal de software, así como supervisor de todas las actividades y productos del proyecto. Es un profesional _senior_ especialista en sistemas inteligentes de transporte público, conocedor de la realidad y los actores del sector en Costa Rica y la situación en Latinoamérica.

Las personas especialistas en transporte público (**RH2**) y análisis de datos (**RH3**) son especialistas _senior_ del tema en Costa Rica con amplia experiencia y conocimiento de su área, quienes aportarán criterios técnicos para la toma de decisiones de diseño.

La persona especialista en diseño de servicios y diseño gráfico (**RH4**) es un profesional _senior_ que orientará las decisiones de diseño con criterios de accesibilidad, experiencia del usuario y perspectiva de género, al mismo tiempo que guiará la ejecución de los productos de diseño gráfico. Junto con esta persona trabajará un asistente de diseño gráfico (**RH10**), que facilitará la creación de material audiovisual a gran escala para diversos medios impresos y digitales.

Los desarrolladores (**RH5**, **RH6**, **RH7**) son profesionales _junior_ con bases en programación y desarrollo web (backend / frontend) que participarán de la creación de las interfaces, bases de datos, documentación técnica y otras actividades y resultados similares. Junto a los desarrolladores estará una persona asistente en ingeniería eléctrica (**RH9**), que participará en la generación de documentación técnica vinculada con, por ejemplo, GTFS o las interfaces de programación de aplicaciones (API).

La persona especialista en comunicación con especialización en relaciones públicas (**RH8**) es un profesional _junior_ capacitado para orientar la formulación e implementación de la estrategia de comunicación del proyecto. Junto con esta persona estará un asistente de comunicación colectiva (**RH12**), que trabajará en la investigación y creación de material multimedia, entre otros.

La persona asistente en derecho (**RH11**) será la encargada de hacer una investigación exhaustiva de la normativa vigente en Costa Rica y de participar en el planteamiento de un nuevo marco regulatorio para el sistema de información propuesto.

| **Actividad** | **RH1**  | **RH2** | **RH3** | **RH4** | **RH5**  | **RH6**  | **RH7**  | **RH8** | **RH9** | **RH10** | **RH11** | **RH12** |
| ------------- | -------- | ------- | ------- | ------- | -------- | -------- | -------- | ------- | ------- | -------- | -------- | -------- |
| **C1A1**      | •        | •       | •       | •       |          |          |          |         |         |          |          |          |
| **C1A2**      | •        | •       |         |         |          |          |          |         |         |          | •        |          |
| **C1A3**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C1A4**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C1A5**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C1A6**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C1A7**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C1A8**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C1A9**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C1A10**     | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C1A11**     | •        |         |         |         | •        | •        | •        |         | •       |          |          |          |
| **C1A12**     | •        | •       | •       | •       | •        | •        | •        |         | •       |          | •        |          |
| **C2A1**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C2A2**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C2A3**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C2A4**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C2A5**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C2A6**      | •        | •       | •       |         | •        | •        | •        |         |         |          |          |          |
| **C3A1**      | •        | •       | •       |         | •        | •        | •        | •       |         |          |          |          |
| **C3A2**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C3A3**      | •        |         |         |         | •        | •        | •        | •       |         |          |          |          |
| **C3A4**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C4A1**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C4A2**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C4A3**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C4A4**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C4A5**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C4A6**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C4A7**      | •        |         |         |         | •        | •        | •        |         | •       |          |          |          |
| **C4A8**      | •        |         |         |         | •        | •        | •        |         |         |          |          |          |
| **C5A1**      | •        | •       | •       | •       | •        | •        |          | •       | •       | •        |          | •        |
| **C5A2**      | •        |         |         | •       | •        | •        |          | •       |         |          |          |          |
| **C5A3**      | •        | •       | •       | •       | •        | •        |          | •       |         |          |          |          |
| **C5A4**      | •        |         |         |         | •        | •        |          |         |         |          |          |          |
| **C5A5**      | •        | •       | •       | •       | •        | •        |          | •       | •       | •        |          | •        |
| **C5A6**      | •        |         |         |         | •        | •        |          |         |         |          |          |          |
| **C6A1**      | •        | •       | •       | •       | •        |          |          |         | •       |          |          |          |
| **C6A2**      | •        | •       | •       | •       | •        |          |          |         | •       | •        |          |          |
| **C6A3**      | •        | •       | •       | •       | •        |          |          |         | •       | •        |          |          |
| **C6A4**      | •        | •       | •       | •       | •        |          |          |         |         | •        |          |          |
| **C6A5**      | •        |         |         | •       | •        |          |          |         |         | •        |          |          |
| **C6A6**      | •        | •       | •       | •       | •        |          |          |         | •       | •        |          |          |
| **C6A7**      | •        |         |         | •       | •        |          |          |         |         | •        |          |          |
| **C6A8**      | •        |         |         | •       | •        |          |          |         |         | •        |          |          |
| **C7A1**      | •        |         |         | •       |          |          |          | •       |         |          |          | •        |
| **C7A2**      | •        |         |         | •       |          |          |          | •       |         |          |          | •        |
| **C7A3**      | •        |         |         | •       |          |          |          | •       |         |          |          | •        |
| **C7A4**      | •        |         |         | •       |          |          |          | •       |         | •        |          | •        |
| **C7A5**      | •        |         |         |         |          |          |          | •       |         |          |          | •        |
| **C7A6**      | •        |         |         |         |          |          |          | •       |         |          |          | •        |
| **C7A7**      | •        |         |         |         |          |          |          | •       |         |          |          | •        |
| **Horas**     | **1387** | **82**  | **82**  | **282** | **2254** | **2079** | **1906** | **212** | **346** | **346**  | **87**   | **87**   |

## Recursos informáticos

Para el proyecto son necesarias las siguientes herramientas:

| Ítem                                      | Descripción                                                                                                                                                                                                                                                                                        |
| ----------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Equipo computacional y espacio físico** | Las personas involucradas utilizarán computadoras institucionales sin requerimientos técnicos específicos y trabajarán en modalidad híbrida de teletrabajo y espacios físicos de la universidad.                                                                                                   |
| **Alojamiento de código y materiales**    | El código y los materiales visuales desarrollados estarán alojados en un repositorio en la nube propiedad de SIMOVI y no tienen ningún costo asociado.                                                                                                                                             |
| **Almacenamiento de datos del sistema**   | Los datos son almacenados en servidores de la Universidad de Costa Rica. El costo de este rubro es asignado como contrapartida con un valor indicado en el presupuesto del proyecto.                                                                                                               |
| **Servidores de prueba**                  | Igual que para el almacenamiento de datos, para las pruebas de validación de los sistemas el equipo de desarrollo utilizará la infraestructura digital de la Universidad de Costa Rica que está a disposición de SIMOVI, incluyendo servidores virtuales privados (VPS) de capacidades apropiadas. |
| **Monitoreo de desempeño y seguridad**    | Para el monitoreo de desempeño y seguridad será utilizado software especializado y estándar en la industria que no requiere compra de licencias y por tanto no tiene costos asociados.                                                                                                             |
| **Equipos electrónicos para pruebas**     | El proyecto no incluye recolección de datos en tiempo real, y por tanto no es necesario el uso de equipos especiales como GPS o similares.                                                                                                                                                         |

## Recursos complementarios

En el presupuesto del proyecto fueron incluidos los siguientes rubros adicionales.

| **Partida**            | **Descripción**                                                 | **Justificación**                                                                                                                                                                                                                                                 |
| ---------------------- | --------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2\. Servicios externos | Alimentación para reuniones de trabajo                          | Las actividades C1A1, C2A6, C5A5, C6A7 y C7A1 incluyen sesiones de trabajo y capacitaciones con las instituciones públicas responsables y con grupos de usuarios del servicio para fomentar el diseño participativo en el proyecto y la validación de propuestas. |
| 6\. Otros costos       | Impresión y materiales para fabricación de prototipos de diseño | Los resultados esperados C5P1, C6P2, C6P3 y C7P1 requieren prototipos para diseño y evaluación de parte de los usuarios, una etapa central para fomentar el diseño participativo en el proyecto y la validación de propuestas.                                    |

## Contribución propia de recursos

El financiamiento proporcional de parte de la Fundación de la Universidad de Costa Rica para la Investigación (FundaciónUCR) indicado en el presupuesto corresponde a los siguientes rubros:

- El uso de servidores institucionales en la nube durante la ejecución del proyecto. Este es un servicio provisto por el Centro de Informática de la Universidad de Costa Rica a solicitud de SIMOVI y FundaciónUCR.
- El uso de computadoras y espacios físicos de la universidad. Esto incluye computadoras y espacios físicos como aulas, salas de reuniones o auditorios en los edificios de la Escuela de Ingeniería Eléctrica y la Facultad de Ingeniería.

Este es un proyecto intensivo en trabajo digital técnico y creativo que, por su naturaleza y alcances, no tiene necesidad de materias primas u otros gastos comunes. Esta es la razón por la cual la mayor parte del presupuesto es en los rubros vinculados con personal y asistencias, mientras que los principales costos asociados con desarrollo de software, como alojamiento virtual, licencias de software, compra de equipos computacionales y alquiler de espacios, son solventados con la contribución propia de la Universidad de Costa Rica.

## Datos requeridos

La recopilación de la información para crear los conjuntos de datos GTFS requiere de, al menos, el acceso a los recursos institucionales de la tabla siguiente.

La recopilación corre por cuenta del equipo desarrollador con la colaboración de las instituciones responsables. Es importante notar que no es necesaria la recolección de datos en campo, inclusive cuando GTFS incluye datos geoespaciales como la ubicación de las paradas o las trayectorias de las rutas.

El Consejo de Transporte Público la Autoridad Reguladora de los Servicios Públicos ya disponen de la información geoespacial y documental necesaria y son las entidades encargadas de actualizar esos datos en sus sistemas internos.

| **Institución** | **Descripción**                                                                                                                             | **Formato**                                                                                  |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| CTP             | Base de datos administrativa con información básica de las empresas concesionarias: nombre, rutas asociadas, correo electrónico y teléfono. | Copia de la base de datos (SQL) o exportación en archivo tipo Excel.                         |
| CTP             | Base de datos geoespacial con las paradas (incluyendo nombre y coordenadas) y recorridos o trayectorias.                                    | Copia de la base de datos en un archivo tipo SQL que permita la réplica de la base de datos. |
| CTP             | Documentos que especifiquen la operación del servicio, incluyendo: horarios, paradas, rutas (recorridos o ramales), días de operación       | Documentos PDF, Word o cualquier otro formato digital.                                       |
| ARESEP          | Todas las tarifas asociadas con las rutas.                                                                                                  | Exportación en archivo tipo Excel.                                                           |

### Datos y confidencialidad

- La Universidad de Costa Rica asume completamente la gestión, resguardo y confidencialidad de los datos solicitados a las instituciones públicas para la ejecución del proyecto.
- No es necesaria la recopilación de ningún dato de información personal identificable.
- No hay costos asociados con la recopilación de datos.

## Licencias de uso

Alineado con los propósitos del proyecto, el software y la documentación de las herramientas tecnológicas tienen una política de código abierto con licencias permisivas. Esto quiere decir que el código puede ser reproducido, modificado y reutilizado sin restricciones adicionales.

Por su parte, los datos publicados del servicio de transporte público serán abiertos y de dominio público, sin restricciones de acceso y uso, según el espíritu del proyecto. GTFS no publica información personal ni empresarial (excepto la información de contacto) y por tanto no son necesarios pasos adicionales de solicitud de permisos de uso de los datos.

## Seguridad de la información y ciberseguridad

El proyecto sigue los siguientes mecanismos de desarrollo seguro de software para salvaguardar la información recopilada y para evitar ataques cibernéticos.

|         | **Área**                     | **Descripción**                                                                                                                                                                                                                          |
| ------- | ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **CS1** | Servidores                   | Durante el período de desarrollo, el sistema estará alojado en los servidores de la Universidad de Costa Rica, los cuales cuentan con seguridad de alto nivel y atención 24/7 a ataques.                                                 |
| **CS2** | Código fuente                | El código fuente no incluye ninguna información personal, institucional o empresarial sensible y será almacenado plataformas que implementan medidas robustas de seguridad, estándar en la industria.                                    |
| **CS3** | Bases de datos               | Las bases de datos tendrán control de acceso mediante autenticación con credenciales seguras y políticas de contraseñas robustas. Las bases de datos tendrán además políticas de respaldo periódico para evitar pérdidas de información. |
| **CS4** | Cifrado                      | Todo el tráfico de las comunicaciones hacia o desde el sistema será cifrado mediante protocolos HTTPS/TLS y otros similares.                                                                                                             |
| **CS5** | Autenticación y autorización | La autenticación y autorización tendrán mecanismos con expiración y renovación controlada para el acceso de personas o bien de otros sistemas digitales que utilizan el servicio.                                                        |
| **CS6** | Datos de transporte público  | Para el monitoreo de los datos de transporte público habrá registros de actividad para la trazabilidad, auditoría y detección de anomalías en su manipulación.                                                                           |
| **CS7** | Desempeño y seguridad        | Para el monitoreo de desempeño y seguridad será utilizado software especializado con sistemas de alertas 24/7 para detección de ciberataques o problemas de funcionamiento.                                                              |
| **CS8** | Aplicaciones web             | Será implementados mecanismos de validación de entradas en interfaces web para prevenir inyecciones maliciosas (SQL, XSS, CSRF), que son estrategias comunes de ataque.                                                                  |

# 6\. Cronograma

El proyecto tiene una duración de **16 meses**, divididos en **8 bimestres**.

El planteamiento del proyecto define seis hitos, descritos a continuación.

## Hitos

1. **Inicio (mes 1)**: Comienzo formal del proyecto. Inicia comunicación periódica con las instituciones y la integración con bases de datos institucionales.
2. **Revisión de datos (segundo bimestre)**: Primera entrega del levantamiento de las rutas en formato GTFS para revisión y validación institucional.
3. **Publicación de GTFS (cuarto bimestre)**: Publicación de los datos validados en plataformas de planificación de viajes (Google Maps y similares) y en una versión básica del sitio web, junto con la formalización del servidor y base de datos GTFS. En esta etapa los datos ya son utilizables por los pasajeros del transporte público. La actualización de datos es responsabilidad del equipo desarrollador (la transferencia de responsabilidades de gestión de datos a las instituciones ocurre al final del proyecto, hito F.).
4. **Evaluación (sexto bimestre)**: Etapa previa al lanzamiento público, donde los componentes tecnológicos son sometidos a revisión institucional y las nuevas funcionalidades son desarrolladas.
5. **Lanzamiento público (sétimo bimestre)**: Despliegue público del sistema de información para el transporte público de Costa Rica con todas las funcionalidades planteadas y los canales de comunicación previstos activados. Inicia período de acompañamiento a las instituciones para la gestión de las herramientas desarrolladas.
6. **Final (mes 16)**: Conclusión de labores, lanzamiento de los desarrollos de software restantes (según tabla de entrega de los resultados esperados a continuación), publicación de todos los manuales y la documentación para la gestión del sistema, transferencia de responsabilidades de gestión de datos a las instituciones designadas.

A continuación, hay una tabla con los períodos de entrega de cada resultado esperado del proyecto.

## Entrega de los resultados esperados

| **Código** | **Nombre**                                            | **Hito** | **Mes (de 16)** |
| ---------- | ----------------------------------------------------- | -------- | --------------- |
| C1P1       | Documentación de datos GTFS                           | B        | 3               |
| C1P2       | Publicación de datos GTFS Schedule                    | C        | 7               |
| C1P3       | Modelo de gobernanza de datos y sistemas              | D        | 11              |
| C2P1       | Base de datos especializada para GTFS                 | B        | 3               |
| C2P2       | Editor web administrativo de GTFS Schedule            | D        | 11              |
| C2P3       | Documentación y manual operativo del editor GTFS      | F        | 16              |
| C3P1       | Documentación y lineamientos de alertas operativas    | D        | 11              |
| C3P2       | Sistema web de gestión de alertas operativas          | F        | 15              |
| C4P1       | Interfaz de acceso a datos estructurados              | C        | 7               |
| C4P2       | Interfaz de datos en tiempo real y eventos            | D        | 11              |
| C4P3       | Interfaz de consultas semánticas y contextuales       | E        | 13              |
| C4P4       | Interfaz de servicios computacionales                 | E        | 13              |
| C4P5       | Documentación y portal para desarrolladores           | F        | 16              |
| C5P1       | Sitio web oficial del transporte público              | E        | 14              |
| C5P2       | Interfaz administrativa para la gestión de contenidos | F        | 16              |
| C6P1       | Revisión de nomenclatura                              | C        | 7               |
| C6P2       | Manual de comunicación visual                         | D        | 11              |
| C6P3       | Manual técnico de señalización                        | F        | 15              |
| C6P4       | Generador automático de señalización                  | F        | 15              |
| C7P1       | Estrategia y lineamientos de comunicación             | D        | 11              |
| C7P2       | Portafolio institucional de comunicación              | E        | 14              |
| INF1       | Informes bimestrales                                  | –        | 2, 4, 8, 10, 14 |
| INF2       | Informes semestrales                                  | –        | 6, 12           |
| INF3       | Informe final del proyecto                            | F        | 16              |

#

# Bibliografía

1. Qureshi, K. N., & Abdullah, A. H. (2013). A survey on intelligent transportation systems. _Middle-East Journal of Scientific Research_, _15_(5), 629-642.
2. Vredenborg, M., Van Kasteren, A., & Masthoff, J. (2025). Personalization in public transport passenger information systems: A systematic review and framework. _ACM Computing Surveys_, _57_(9), 1-38.
3. Abarca, F., Araya, M. A. (2025). Estudio de la información del servicio de transporte público en Costa Rica. _Ingeniería: Revista de la Universidad de Costa Rica_, _35_(5), 57-66.
4. Garg, T., & Kaur, G. (2023). A systematic review on intelligent transport systems. _Journal of Computational and Cognitive Engineering_, _2_(3), 175-188.
5. van Ardenne, M. T., Cebecauer, M., Cats, O., & Ma, Z. (2025). Personalised passenger information systems in public transport: a review and a 5-level personalisation taxonomy. _Transport Reviews_, _45_(6), 1016-1047.
6. Concas, S., Kummetha, V. C., & Staes, L. (2024). Mobility data—standards and specifications for interoperability. _FTA Res. Rep._, (267).
7. Yuan, Y., Zhang, Y., Ding, J., & Li, Y. (2026). WorldMove, a global open data for human mobility. _Scientific Data_.
8. McHugh, B. (2013). Pioneering open data standards: The GTFS story. _Beyond transparency: open data and the future of civic innovation_, 125-135.
9. Wu, J., Du, B., Gong, Z., Wu, Q., Shen, J., Zhou, L., & Cai, C. (2023). A GTFS data acquisition and processing framework and its application to train delay prediction. _International Journal of Transportation Science and Technology_, _12_(1), 201-216.
10. Abarca, F., Murillo, J. D., Segura, D., Vargas, J., Cordero, A., Murillo, E., ... & Coto, M. (2024, November). A System-Level Design for a Public Transportation Information System in Costa Rica. In _2024 IEEE 42nd Central America and Panama Convention (CONCAPAN XLII)_ (pp. 1-7). IEEE.
11. Abarca Calderón, F., Segura Cruz, J. D., & Vargas Céspedes, E. J. Concentrador de datos en tiempo real para servicios de información en el transporte público.
12. Abarca, F., Cordero, A., & Murillo, E. J. (2025). Recolección en tiempo real de datos de telemetría y rastreo en el transporte público. _Memoria de conferencias de las Jornadas de Investigación de la Facultad de Ingeniería_, 40.

# Anexos

## A1. Requisitos institucionales

Los siguientes son requisitos y supuestos relacionados con las instituciones públicas participantes, necesarios para el adecuado desarrollo del proyecto.

|         | **Nombre**                                                                           | **Descripción**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | **Requisito**                                                                                                                                                                        |
| ------- | ------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **R1**  | Comunicación institucional y personas de contacto                                    | Las decisiones en el proyecto deben ser tomadas en coordinación con las instituciones involucradas, para lo cual es necesario tener canales de comunicación adecuados.                                                                                                                                                                                                                                                                                                                                                                                                                                                | Designación de una persona dentro de cada institución como punto de contacto para consultas.                                                                                         |
| **R2**  | Acceso a los datos institucionales de rutas y paradas georreferenciadas              | Para la ejecución de todos los alcances de este proyecto, es necesaria la integración con la totalidad de los datos resultantes del trabajo de la licitación pública 2020LN - 000001 - 0008600001 denominada "Adquisición de software de información geográfica y conformación de base de datos con información geoespacial de levantamiento en campo y almacenamiento en nube" y sus actualizaciones, que incluye la geolocalización de todas las paradas del país y la cartografía digital de todas las rutas.                                                                                                      | Acceso programático a una copia de la base de datos.                                                                                                                                 |
| **R3**  | Acceso e integración con los datos de tarifas                                        | Una parte importante de GTFS es la especificación de las tarifas para la publicación de un GTFS _Schedule_ completo y útil, manejando las complejidades tarifarias con GTFS _Fares v2_.                                                                                                                                                                                                                                                                                                                                                                                                                               | Acceso e integración con las bases de datos que mantienen las tarifas oficiales para automatizar la actualización.                                                                   |
| **R4**  | Aceptación de la licencia abierta para la publicación de datos                       | La publicación de GTFS Schedule debe estar regida por una licencia abierta que garantice su libre acceso, uso y reutilización por parte de la ciudadanía, el sector privado y las instituciones públicas. La licencia recomendada es Creative Commons Attribution 3.0 (CC BY 3.0), bajo los principios FAIR para datos.                                                                                                                                                                                                                                                                                               | Acuerdo del Comité Coordinador declarando la licencia abierta para la publicación de datos.                                                                                          |
| **R5**  | Autorización para la representación ante plataformas digitales de transporte público | La publicación de los datos GTFS en plataformas como Google Maps, Moovit, Transit, Bing Maps, Apple Maps requiere representación de las autoridades de transporte. Es posible que una entidad externa (SIMOVI, en este caso) haga la gestión, pero requiere una autorización oficial en las primeras fases del proceso.                                                                                                                                                                                                                                                                                               | Autorización de las autoridades de CTP e INCOFER para publicar los datos, siguiente los procedimientos que establezca cada plataforma.                                               |
| **R6**  | Infraestructura informática para la fase de operaciones                              | Luego del diseño e implementación del proyecto, realizado en infraestructura propia de SIMOVI, es necesario el compromiso de las instituciones públicas involucradas para continuar con la operación y mantenimiento de los sistemas informáticos con la infraestructura necesaria.                                                                                                                                                                                                                                                                                                                                   | Al menos dos servidores tipo VPS de prestaciones medianas vinculados con los dominios oficiales, siguiendo las recomendaciones de seguridad y respaldo de la institución anfitriona. |
| **R7**  | Adquisición de nombres de dominio (URL) exclusivos para el servicio                  | Para la publicación de los datos, el sitio web, las interfaces tecnológicas y la documentación, es necesario tener un nombre de dominio (URL) propio del servicio de transporte público. Como recomendación preliminar de la estrategia de educación y promoción de este proyecto, no es aconsejable utilizar un dominio asociado con ninguna de las instituciones involucradas (por ejemplo, [ctp.go.cr](http://ctp.go.cr/) o [bccr.fi.cr](http://bccr.fi.cr/)) porque la información del transporte público debería tener su propia marca e identidad, desligada de la estructura administrativa que le da soporte. | Adquisición y pago anual de un nombre de dominio específico del servicio, para alojar el sitio web junto con otras herramientas y documentación.                                     |
| **R8**  | Revisión de las propuestas de identidad visual y señalización                        | La identidad visual y la señalización del transporte público son, por su naturaleza, las partes más visibles del servicio, y las propuestas que resulten de este proyecto requieren revisión y aprobación de las instituciones rectoras. La propuesta será consultada desde el principio con los departamentos técnicos correspondientes y siguiendo las normas vigentes a nivel nacional e internacional.                                                                                                                                                                                                            | Revisión y respuestas oficiales a las propuestas de identidad visual y señalización.                                                                                                 |
| **R9**  | Coordinación en las tareas de relaciones públicas                                    | Uno de los componentes de este proyecto es la creación de una estrategia de educación sobre los nuevos servicios digitales y la promoción del transporte público, incluyendo un conjunto de materiales útiles para uso en prensa, redes sociales y otros medios. La potestad de publicación recae sobre cada una de las instituciones involucradas, sin embargo, la recomendación es la coordinación de una campaña uniforme en los momentos claves del proyecto.                                                                                                                                                     | Revisión y respuestas oficiales a la estrategia de comunicación.                                                                                                                     |
| **R10** | Registro de posibles marcas, símbolos u otra propiedad intelectual generada          | La propuesta de identidad visual y la estrategia de educación y promoción generarán una cantidad importante de contenidos aptos para la protección de propiedad intelectual. Las instituciones públicas involucradas deben estar dispuestas a hacer un registro o bien aceptar una licencia de uso apropiada para no limitar su uso apropiado, pero tampoco permitir su uso indebido.                                                                                                                                                                                                                                 | Revisión y respuestas oficiales a los procesos de registro de propiedad intelectual.                                                                                                 |
| **R11** | Supervisión de la calidad de los datos geoespaciales                                 | Las instituciones deben reportar los cambios en la información geoespacial que afecten la calidad y fidelidad de los datos. Para esto estableceremos mecanismos apropiados de actualización.                                                                                                                                                                                                                                                                                                                                                                                                                          | Responsabilidades institucionales para la actualización de datos geoespaciales                                                                                                       |

## A2. Riesgos y mitigación

La siguiente tabla muestra una lista de situaciones que representan un riesgo para la ejecución del proyecto, su nivel de riesgo como una combinación de la severidad y probabilidad de ocurrencia, y las medidas de mitigación propuestas.

| **Descripción del riesgo**                                                                                                                                                                   | **Nivel de riesgo**                                                                                                                               | **Medidas de mitigación**                                                                                                                                                                             |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Dificultades de comunicación institucional.                                                                                                                                                  | **Muy bajo**: las instituciones han mostrado buena disposición y tienen un mandato del Comité Director.                                           | Solicitud de intermediación con el Comité Director.                                                                                                                                                   |
| No hay acceso programático a las bases de datos de CTP, es decir, mecanismos automatizados para recopilar los datos para GTFS.                                                               | **Mediano**: el diseño del sistema original no contemplaba integración con nuevos servicios, sin embargo, se trata de una base de datos estándar. | Coordinación con el departamento de tecnologías de CTP y con la empresa ejecutora de la licitación pública 2020LN - 000001 - 0008600001 para hacer las adaptaciones necesarias.                       |
| No hay acceso programático a las bases de datos de tarifas de ARESEP, es decir, mecanismos automatizados para recopilar los datos para GTFS.                                                 | **Bajo**: los datos son de dominio público, aunque requieren integración.                                                                         | Solicitud de intermediación con el Comité Director.                                                                                                                                                   |
| Hay obstáculos institucionales para la publicación de los datos abiertos del servicio.                                                                                                       | **Bajo**: las instituciones han demostrado disposición y tiene mandato legal sobre la información pública.                                        | Solicitud de intermediación con el Comité Director y apelar a la Ley Marco de Acceso a la Información Pública.                                                                                        |
| Falta de autorización para las gestiones con las plataformas digitales de transporte público.                                                                                                | **Bajo**: SIMOVI tiene amplia experiencia en la gestión de datos con Google Transit.                                                              | Solicitud de intermediación con el Comité Director.                                                                                                                                                   |
| Indisponibilidad de recursos de TI de parte de las autoridades para la fase operativa del sistema.                                                                                           | **Bajo**: las demandas de recursos para la operación de este proyecto son bajas.                                                                  | Uso temporal de recursos informáticos de la Universidad de Costa Rica hasta encontrar una solución institucional.                                                                                     |
| No hay un dominio (URL) disponible para los servicios digitales del transporte público.                                                                                                      | **Bajo**: la elección del dominio es una recomendación del mismo proyecto y el acuerdo de compra es sencillo.                                     | Solicitud de intermediación con el Comité Director.                                                                                                                                                   |
| No hay aprobación de la identidad visual de parte de las autoridades o hay normativa que impide su uso.                                                                                      | **Mediano**: es necesario recalcar a las partes que este diseño es independiente de la identidad institucional.                                   | Crear un proceso de diseño participativo, con la consulta de las partes interesadas en cada fase para evitar inconvenientes en la propuesta.                                                          |
| Negativa para participar de esfuerzos conjuntos de relaciones públicas o políticas institucionales de comunicación diferentes a los propuestos o a los de otras instituciones participantes. | **Alto**: las políticas y el tono del mensaje pueden diferir entre la propuesta y las instituciones y jerarcas.                                   | Crear un proceso de diseño participativo, con la consulta de las partes interesadas en cada fase para evitar inconvenientes en la ejecución de la propuesta.                                          |
| Negativa de los acuerdos de registro de elementos de propiedad intelectual generados en el proyecto.                                                                                         | **Bajo**: este es un proceso rutinario que es consecuencia natural de la definición de un manual de identidad visual.                             | Crear un proceso de diseño participativo, con la consulta de las partes interesadas en cada fase para evitar inconvenientes en la propuesta.                                                          |
| Inconsistencias geométricas, desactualización territorial y/o cambios no reportados en campo, problemas de calidad y actualización espacial.                                                 | **Alto**: la diversidad de actores y la precisión de las herramientas utilizadas pueden afectar la calidad de los datos.                          | Crear un mecanismo de actualización de datos geoespaciales coordinado con el flujo de creación y publicación de los datos GTFS. Favorecer la modularización y las fuentes únicas de datos confiables. |
