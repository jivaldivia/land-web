---
title: "Web LAND — Documento de traspaso a desarrollo (versión B)"
subtitle: "Implementación en WordPress de la propuesta «Nos encanta meternos en problemas»"
date: "30 de noviembre de 2026"
---

# 1. Resumen

**Versión B (elegida).** Este paquete corresponde a la versión B de la maqueta, que incorpora los comentarios del área de desarrollo: menos información en el inicio, pausas visuales entre secciones y una página por servicio para posicionamiento en buscadores. Es la versión que se implementa.

**Actualización del 30-11-2026 (tarde).** Respecto del paquete anterior de la versión B: nueva disciplina Social Media (seis en total, con su página), cinta de clientes con logos en gris, pausa satelital rediseñada (frase, marcador animado y franja más baja), pausa del vinilo con foto luminosa y velo crema, fotos de oficina nuevas con tratamiento de color, acento morado en la red de creadores, título de contacto ajustado al ancho, botón «volver» con destello amarillo, indicador de scroll flotante y menú «Somos». El detalle está en las secciones 4 a 7 y 10.


Este documento entrega a desarrollo la nueva web de LAND (agencia.land) para construirla en WordPress, con todo el contenido editable desde el administrador. La maqueta funcional ya está aprobada en diseño, textos e interacciones; el trabajo de desarrollo es llevarla a producción sin perder lo que la hace distinta.

| Ítem | Detalle |
|---|---|
| Cliente interno | LAND (agencia.land) |
| Responsable en LAND | Juan Ignacio Valdivia I., Director General Creativo |
| Contacto | contacto@agencia.land |
| Maqueta de referencia | Carpeta `02_Maqueta/` de este paquete (abrir con un servidor local; ver sección 2) |
| Plataforma de destino | WordPress, con contenido 100% editable por el equipo de LAND |
| Concepto | «Nos encanta meternos en [problemas].» |

**Regla principal:** la maqueta es la referencia de diseño, textos y comportamiento. Su código sirve como guía y puede reutilizarse en parte, pero no está pensado para producción tal cual (todo vive en un solo archivo y algunos datos están precalculados por una limitación del entorno de maqueta; ver sección 7.3).

# 2. Contenido del paquete

| Carpeta | Qué contiene |
|---|---|
| `01_Documento_de_traspaso` | Este documento en Word y en Markdown. |
| `02_Maqueta` | La web funcional: `index.html`, `sat-data.js`, `case-data.js`, `fonts/`, `img/`. |
| `03_Contenido` | `contenido.json`: todos los textos, casos, personas, áreas, cifras y respuestas, ordenados según el modelo de contenido de la sección 5. |
| `04_Assets` | Logos de LAND, logos de clientes en gris, fotos de socios, imágenes de casos, galerías, imágenes satelitales (hero y pausa), fotos de oficina procesadas y originales, foto de creadores y tipografías. |

**Cómo ver la maqueta:** abrir una terminal en `02_Maqueta` y ejecutar `python3 -m http.server 8000`; luego abrir `http://localhost:8000`. Abrirla con doble clic (`file://`) funciona, pero algunos navegadores bloquean partes del efecto de puntos.

# 3. Alcance de la versión en WordPress

## 3.1 Qué debe poder editar LAND sin desarrollador

- Todos los textos de todas las secciones, incluidos titulares, bajadas, botones y notas.
- Casos: crear, editar, ordenar, ocultar; imágenes, cifras, galería y socio de contacto.
- Personas: socios y equipo, con foto, sobrenombre, cargo, área, orden y datos de perfil.
- Áreas de servicio, pasos del método, cifras, reconocimientos y lista de clientes.
- Respuestas del campo interactivo del inicio, con sus palabras clave.
- Imágenes satelitales del inicio con sus coordenadas y nombres.
- Menú, footer, redes sociales y datos de contacto.

## 3.2 Stack recomendado

| Pieza | Recomendación | Motivo |
|---|---|---|
| Tema | Tema a medida (clásico o híbrido), sin constructores visuales | El diseño y las animaciones son específicos; un constructor (Elementor, Divi) agregaría peso y limitaría el control. |
| Campos | Advanced Custom Fields PRO | Campos estructurados, repetidores, relaciones y páginas de opciones. Es la forma más segura de que el equipo edite sin romper el diseño. |
| Tipos de contenido | Custom Post Types `caso` y `persona`, taxonomía `area_equipo` | Ver sección 5. |
| SEO | Yoast SEO o Rank Math | Títulos, descripciones, Open Graph, sitemap. |
| Formularios | Gravity Forms o WPForms (o endpoint REST propio) | Para guardar el desafío escrito en el inicio y el contacto (sección 9). |
| Cookies | Complianz o CookieYes | Consentimiento antes de activar medición. |
| Imágenes | Conversión automática a WebP/AVIF (ShortPixel, Imagify o el servidor) | Reduce el peso cerca de un 40%. |
| Medición | Google Analytics 4 (vía Site Kit o GTM) | Eventos definidos en la sección 8. |
| Caché | La que ofrezca el hosting, o WP Rocket | Rendimiento. |

Mantener los plugins al mínimo. Cada plugin agregado debe justificarse.

# 4. Arquitectura de información y URLs

La maqueta es una sola página con vistas internas. En WordPress, los casos y el equipo deben ser páginas reales, indexables y compartibles.

| Página | URL | Origen en la maqueta |
|---|---|---|
| Inicio | `/` | Página principal con todas las secciones |
| Caso | `/casos/{slug}/` | Vista `#caso-…` |
| Servicio (6) | `/servicios/{slug}/` | Vista `#servicio-…` (creatividad, estrategia, medios, performance, social-media, tecnologia) |
| Equipo | `/equipo/` | Vista `#equipo` |
| Creadores de contenido | `/creadores/` | Vista `#creadores` |
| Política de privacidad | `/politica-de-privacidad/` | No existe; crear (sección 9) |

Slugs de casos sugeridos: `accenture`, `cuprum`, `electricas`, `lub`, `iram`.

**Orden de secciones del inicio (versión B):** Hero con campo interactivo → Respuesta al desafío (aparece al enviar) → Cinta de clientes → Manifiesto → Casos → **Pausa 1** (imagen satelital de Santiago, franja baja, con la frase «Desde arriba se ve distinto. Desde [aquí], también.» y el marcador de Las Condes) → Qué hacemos (seis filas con enlace a cada servicio) → En cifras y reconocimientos → **Pausa 2** (foto del vinilo de la oficina con velo crema y la frase de los puntos) → Socios → Franja de creadores → Contacto → Footer.

El Método ya no está en el inicio: se muestra dentro de cada página de servicio.

**Menú:** Casos · Qué hacemos · En cifras · Somos · botón «Hablemos →». («Somos» lleva a la sección de socios; en el footer, columna «Explora», también dice «Somos».) Son anclas dentro del inicio; desde una página interna deben llevar a `/#ancla`.

# 5. Modelo de contenido

Todo el contenido vigente está en `03_Contenido/contenido.json` con esta misma estructura, listo para cargar o importar.

## 5.1 Opciones globales (página de opciones ACF)

| Campo | Tipo |
|---|---|
| Menú (texto + ancla) | Repetidor, o menú nativo de WordPress |
| Botón del menú | Texto + enlace |
| Descripción del footer | Texto |
| Texto sobre redes | Texto |
| Redes sociales (red, URL) | Repetidor |
| Dirección, correo de contacto | Texto |
| Copyright | Texto |
| Correos de postulaciones y de prensa | Correo |

## 5.2 Página de inicio (grupos de campos por sección)

| Sección | Campos |
|---|---|
| Hero | Etiqueta de servicios (repetidor; hoy seis disciplinas); titular en tres partes (texto, texto, palabra entre corchetes); bajada; etiqueta oculta del campo; ejemplos que se escriben solos (repetidor); imágenes satelitales (repetidor: imagen, coordenadas, nombre). |
| Respuesta al desafío | Encabezados de los tres bloques; nota de transparencia; respuestas (repetidor: ejemplo, palabras clave, titular, texto, caso relacionado [relación], socio [relación], texto del botón); respuesta general con los mismos campos. |
| Clientes | Título; clientes (repetidor: nombre, logo, orden). Logos en un tono gris #5E5B55 sobre transparente, PNG de 160 px de alto o SVG. El tema calcula el alto visual de cada logo según su proporción para que todos pesen parecido (ver 7.4). |
| Manifiesto | Etiqueta; texto; palabras en cursiva (texto libre, separado por comas). |
| Casos | Título con palabra entre corchetes; casos a mostrar y orden (relación a CPT `caso`); texto y botón de cierre. |
| Qué hacemos | Etiqueta; título («Seis disciplinas. Ninguna trabaja [sola].»); servicios a mostrar (relación al CPT `servicio`, se muestran nombre y frase). |
| Pausas | Pausa 1: imagen, frase en dos líneas (la segunda con palabra entre corchetes y punto amarillo), lugar, coordenadas y posición del marcador (x %, y %). Pausa 2: imagen, opacidad del velo crema, frase en dos líneas. |
| Método | Pasos (repetidor: nombre, texto). Se muestran en las páginas de servicio, no en el inicio. |
| En cifras | Etiqueta; título; cifras (repetidor: valor numérico, prefijo, sufijo, texto); foto; frase de la foto. |
| Reconocimientos | Etiqueta; título; premios (repetidor: premio, detalle, destacado sí/no); nota. |
| Socios | Etiqueta; título; texto del enlace; texto del botón al equipo. |
| Contacto | Título con palabra entre corchetes; bajada; vías (repetidor: etiqueta, valor, enlace; hoy cuatro, incluida «Creo contenido»). |

**Convención de corchetes:** en titulares, la palabra entre `[ ]` se marca con un campo aparte o con una sintaxis simple (por ejemplo, escribir `[sola]` y que el tema la convierta en corchetes gráficos). Debe documentarse para el equipo.

## 5.3 CPT `caso`

| Campo | Tipo | Nota |
|---|---|---|
| Marca | Texto | Se muestra destacada en tarjeta y página. |
| Campaña | Texto | |
| Año | Número | Opcional. |
| Titular del caso | Texto | Va como H1 de la página del caso. |
| Línea de tarjeta | Texto | Una frase. |
| Cifra principal (valor + etiqueta) | Grupo | Tarjeta y ficha amarilla. |
| Imagen de tarjeta | Imagen | Proporción 16:11. |
| Imagen de cabecera | Imagen | Proporción 2:1. |
| La idea | Repetidor de párrafos | El primero se muestra en serif cursiva. |
| El desafío / El hallazgo | Texto largo | **Ocultos hasta tener los briefs reales.** Mostrar solo si tienen contenido. |
| Titular de resultado | Texto | |
| Cifras | Repetidor (valor, etiqueta) | |
| Galería | Galería | Se ve en blanco y negro y pasa a color al pasar el cursor. |
| Socio de contacto | Relación a `persona` (socios) | |
| Orden | Número o orden del menú | |

## 5.4 CPT `servicio` (páginas para SEO)

Una página por disciplina, pensada para posicionar búsquedas como «agencia de performance en Santiago». Estructura según la maqueta: titular, línea descriptiva, 01 Qué hacemos, 02 Cómo trabajamos, 03 Casos, 04 Quiénes lo hacen, 05 Preguntas frecuentes, llamado a contacto y enlaces a las otras disciplinas.

| Campo | Tipo | Nota |
|---|---|---|
| Nombre | Texto | Creatividad, Estrategia, Medios, Performance, Social Media, Tecnología. |
| Imagen de cabecera | Imagen | Foto de la oficina, proporción 21:9 (4:3 en móvil), con posición de encuadre. |
| Frase (titular) | Texto | Va como H1 visual. |
| Línea SEO | Texto | Debe contener la búsqueda principal; definir con datos de Keyword Planner o Search Console. |
| Descripción | Texto largo | |
| Servicios | Repetidor | Idealmente con una línea de detalle cada uno. |
| Casos relacionados | Relación a `caso` | Si está vacío, la sección se oculta. |
| Socios y áreas del equipo | Relación a `persona` y a `area_equipo` | Si está vacío, la sección se oculta. |
| Preguntas frecuentes | Repetidor (pregunta, respuesta) | Marcar con datos estructurados `FAQPage`. |
| Título SEO y meta descripción | Campos de Yoast/Rank Math | Uno por página. |

**Asignaciones de la maqueta (propuestas, por validar):** Creatividad: casos Accenture, Empresas Eléctricas, Clínica IRAM y AFP Cuprum; socios JI y Carlos; equipo Creatividad y Arte. Estrategia: socio Juan Pedro; sin casos ni equipo. Medios: sin casos, socio ni equipo. Performance: caso Lub de Copec; socio Juan Pedro; equipo Performance (se quitó «Social media» de sus servicios). Social Media: equipo Redes sociales; sin casos ni socio; textos propuestos por revisar. Tecnología: equipo Desarrollo; sin casos ni socio.

**No publicar una página de servicio sin al menos un caso y personas asignadas.** Una página vacía no posiciona y debilita la marca. Si al lanzar no están listas, publicar primero Creatividad y Performance.

## 5.5 CPT `persona` y taxonomía `area_equipo`

| Campo | Tipo | Nota |
|---|---|---|
| Nombre visible | Texto | Socios: nombre completo. Equipo: **solo sobrenombre** (decisión de LAND; no publicar apellidos). |
| Iniciales | Texto (2 letras) | Se muestran cuando no hay foto. |
| Cargo | Texto | |
| Área | Taxonomía `area_equipo` | Orden fijo: Cuentas, Creatividad, Arte, Redes sociales, Performance, Desarrollo. |
| Es socio | Sí/No | Los socios van en el inicio y encabezan la página de equipo. |
| Foto | Imagen | Cuadrada, mismo estilo para todos. |
| Encuadre de la foto | Texto (posición) | Solo socios. |
| Pregunta (socios) | Texto | Se muestra en tarjeta y perfil. |
| Trayectoria (socios) | Repetidor | 3 a 5 hitos. |
| LinkedIn, correo (socios) | URL, correo | Si están vacíos, el botón se oculta. |
| Orden | Número | |

**Importante:** los apellidos del equipo no deben quedar en el HTML, en el JSON de la API REST ni en las URLs. Si se usa la API REST de WordPress, revisar qué campos expone.

## 5.6 Red de creadores de contenido (base de datos)

Objetivo: que los creadores postulen desde la web y LAND construya una base de datos para sus marcas, con la opción de usarla a futuro para otras empresas.

**Puntos de entrada:** franja discreta en el inicio, después de Socios, con fondo gris suave #E8E4DA a todo el ancho (foto circular con anillo morado #9B30FF y punto negro, una línea de texto y botón con contorno «Postula como creador» con flecha blanca en círculo morado; es un objetivo secundario y no debe competir con las secciones principales), cuarta vía en Contacto («Creo contenido») y enlace «Creadores» en el footer.

**Campos del formulario** (orden y textos según la maqueta):

| Bloque | Campo | Tipo | Obligatorio |
|---|---|---|---|
| 01 Sobre ti | Nombre y apellido | Texto | Sí |
| | Nombre de creador | Texto | No |
| | Correo | Correo (validado) | Sí |
| | WhatsApp o teléfono | Teléfono | Sí |
| | Ciudad | Texto | No |
| | Región | Lista (16 regiones + «Fuera de Chile») | Sí |
| 02 Tus redes | Red, usuario o enlace, rango de seguidores | Repetidor (1 a 8 filas) | Al menos una red |
| 03 Tu contenido | Temas (20 opciones) | Selección múltiple, máximo 5 | Al menos uno |
| | Formatos (8 opciones) | Selección múltiple | No |
| | Portafolio o media kit | URL | No |
| | Marcas con las que ha trabajado | Texto | No |
| | Qué hace distinto su contenido | Texto largo (600 caracteres) | No |
| 04 Autorizaciones | Mayor de 18 años | Casilla | Sí |
| | Autoriza a LAND a guardar sus datos para proyectos con sus marcas | Casilla | Sí |
| | Autoriza a proponer su perfil a otras empresas o agencias | Casilla | No (consentimiento separado) |

**Almacenamiento y gestión:**

- Guardar cada postulación como registro en WordPress (CPT privado `creador` o entradas de Gravity Forms), **nunca solo por correo**.
- Panel interno para LAND: filtrar por región, red, rango de seguidores, temas y formatos; marcar estado (Nuevo, Revisado, Contactado, Trabajó con LAND, Descartado); notas internas; exportar a CSV.
- Aviso por correo a LAND en cada postulación y correo automático de confirmación al creador.
- Guardar fecha y versión del texto de consentimiento aceptado, por separado para «marcas de LAND» y «otras empresas».
- Solo usuarios autorizados de LAND acceden a la base. Sin exposición en la API REST.
- Proceso para actualizar o borrar los datos de un creador cuando lo pida, y una política de retención (por ejemplo, revisar o borrar perfiles sin actividad después de un plazo que defina LAND).
- Antispam (Turnstile o reCAPTCHA) y límite de envíos.
- Evolución posible: sincronizar con un CRM o con una herramienta de gestión de creadores si la base crece.

**Importante:** el uso para «otras empresas» implica compartir datos personales con terceros. El texto de consentimiento de la maqueta es una propuesta y debe validarlo el asesor legal de LAND antes de publicar.

# 6. Sistema visual

Manda el Sistema de marca LAND (identidad LAND 2.0). Resumen para desarrollo:

| Token | Valor | Uso |
|---|---|---|
| `--negro` | `#111111` | Fondo principal oscuro, texto sobre claro y sobre amarillo. |
| `--crema` | `#F4F1EA` | Fondo claro y texto sobre negro. |
| `--amarillo` | `#FCCE01` | Un uso por pieza: punto final de titulares, anillo, sección de contacto. Nunca texto sobre fondo claro. |
| `--pizarra` | `#303E48` | Fondo de la sección Método. |
| `--suave` | `#5E5B55` | Texto secundario sobre crema. |
| `--suave-d` | `#A19D95` | Texto secundario sobre negro. |
| `--fuerte` | `#76726A` | Líneas y elementos secundarios. **No usar para texto pequeño sobre negro** (no cumple contraste). |
| `--vidrio` | `#C9CACB` | Puntos apagados. |
| `--linea` / `--linea-d` | `#D6D2C8` / `#2B2B2B` | Separadores sobre crema / sobre negro. |
| `--acc` (creadores) | `#9B30FF` | **Solo** en la franja y la página de creadores. Excepción a la paleta, por validar como acento oficial de la red. |
| Gris de logos | `#5E5B55` | Logos de clientes en la cinta. |
| Fondo franja creadores | `#E8E4DA` | |

**Tipografías** (licencia SIL OFL, autoalojadas, en `04_Assets/fuentes`):

- **Archivo** (variable, peso 100–900, ancho 62–125%): titulares en 800 con interletra negativa y ancho 108–112%; texto en 400.
- **Instrument Serif** itálica: solo una palabra o frase destacada.
- **IBM Plex Mono** 400/500: rótulos, datos y cifras, en mayúsculas.
- Precargar Archivo y usar `font-display: swap`.

**Reglas:**

- Titulares en mayúscula de oración, terminados en punto amarillo.
- Corchetes `[ ]` con el mismo peso del titular.
- Sin sombras, degradados ni esquinas redondeadas, salvo botones y etiquetas en píldora.
- Fotos de casos, socios, equipo y mapa en blanco y negro (filtro CSS sobre la imagen original, para que el equipo suba fotos a color).
- **Excepción: fotos de la oficina** (páginas de servicio, página de equipo y pausa 2) van en color con un tratamiento cálido ya aplicado en el archivo: saturación al 80–85 %, contraste suave, amarillo #FCCE01 suave en luces y medios tonos, sombras hacia pizarra y viñeta leve. Las procesadas están en `04_Assets/oficina/` y las originales en `04_Assets/oficina/originales/`. Para fotos nuevas, aplicar el mismo tratamiento antes de subir (o pedirlo a LAND).
- Excepciones puntuales a «sin sombras»: halo suave detrás del texto sobre el mapa satelital (crema) para asegurar lectura. Mantener solo ahí.

**Contenedor y quiebres:** ancho máximo 1240 px con márgenes laterales de `max(5vw, 20px)`. Quiebres usados: 1000, 860 (menú hamburguesa y hero móvil), 760, 600 y 480 px.

# 7. Interacciones y animaciones

Todas las animaciones deben respetar `prefers-reduced-motion: reduce`: sin movimiento, contenido visible de inmediato. La maqueta ya lo hace y sirve de referencia.

## 7.1 Hero: campo de puntos

| Aspecto | Especificación |
|---|---|
| Tecnología | Canvas 2D, un solo `requestAnimationFrame`, se pausa cuando el hero no está visible (IntersectionObserver). |
| Partículas | 5.200 en escritorio, 2.200 bajo 860 px. Ajustar si el rendimiento en móviles de gama baja es menor a 30 fps. |
| Física | Resorte hacia una posición objetivo, con repulsión al cursor. |
| Lente | Escritorio: centro en 77% del ancho y 53% del alto, radio `min(16% ancho, 25% alto)`. Móvil: centro arriba (25% del alto). Anillo amarillo, órbita fina a 1,32 veces el radio, punto amarillo que orbita. |
| Modos | `ring` (anillo) → `map` (imagen satelital en puntos) → `word` (palabra que se escribe) → `land` (los puntos aterrizan en un punto al enviar). |
| Secuencia | Intro en anillo; a los 1,6 s pasa a imagen satelital. Las imágenes rotan cada 5,2 s con barrido. |
| Leyenda | Coordenadas con efecto de letras que se ordenan y nombre del lugar. |
| Imágenes satelitales | 7 originales en `04_Assets/satelitales`. En la maqueta se convirtieron a una grilla de brillo de 144 × 144 (`sat-data.js`). |

## 7.2 Campo interactivo y respuesta

- **Ejemplos que se escriben solos:** 55 ms por letra, pausa de 1,8 s, borrado a 22 ms por letra. Se detiene cuando el usuario enfoca el campo.
- **Clasificación por palabras clave** (expresiones regulares en `contenido.json`). Orden de evaluación: percepción → interna → lanzamiento → medios → diferenciación; gana la primera coincidencia. Sin coincidencia: respuesta general.
- **Respuesta:** aparece bajo el hero en tres bloques (por dónde empezaríamos, un caso relacionado con su cifra, el socio y el botón), con una nota de transparencia que no se debe quitar.
- **Evolución recomendada:** si en el futuro se reemplaza la clasificación por IA, hacerlo con un endpoint propio, sin exponer claves en el navegador, con aviso de privacidad y límites de uso.

## 7.3 Trama de puntos amarillos (casos y socios)

- Al pasar el cursor sobre la foto de un caso, aparece una lente circular que sigue al cursor y muestra la imagen como trama de puntos amarillos. En socios, la trama está invertida (persona en puntos amarillos sobre negro) y crece desde el cursor.
- **En la maqueta** las grillas de brillo están precalculadas en `case-data.js` (72 × 50 para casos y 64 × 64 para socios), porque el entorno de maqueta no permitía leer píxeles de las imágenes.
- **En WordPress se debe calcular en el navegador** desde la imagen subida: dibujarla en un canvas oculto, leerla con `getImageData` y reducirla a la grilla. Así cualquier imagen nueva tiene el efecto sin intervención de desarrollo. Las imágenes deben servirse desde el mismo dominio (o con CORS) para que el canvas no quede bloqueado.

## 7.4 Resto de interacciones

| Componente | Comportamiento |
|---|---|
| Manifiesto | Sección fija de 165 vh; las palabras se encienden una a una según el scroll. |
| Casos | Escritorio: recorrido horizontal fijo controlado por el scroll vertical, con contador «01 / 05». Móvil: carrusel con `scroll-snap`. Tarjeta: etiqueta de marca sobre la foto (se vuelve amarilla con el cursor) y cifra separada del texto por una línea. |
| Qué hacemos | Acordeón: se abre al pasar el cursor (escritorio) o al tocar (móvil). Un anillo amarillo se desplaza al número del área activa. Accesible con `aria-expanded`. |
| Qué hacemos (inicio) | Seis filas; al pasar el cursor el nombre se desplaza y el círculo de la flecha se rellena. |
| Pausa 1 (mapa) | Imagen a todo el ancho, proporción 3,2:1 (4:3 en móvil). Al entrar en pantalla: el anillo amarillo aparece con rebote («tup», 0,7 s, curva `cubic-bezier(.34,1.56,.64,1)`), luego tres ondas finas se expanden en bucle (escala 1 → 4,2, 3 s, desfasadas 1 s). La frase entra desde abajo (0,8 s) y la etiqueta de lugar aparece 1,1 s después, al lado del anillo (bajo el anillo en móvil). Texto negro con halo crema. |
| Pausa 2 (vinilo) | Alto `min(60vh, 580px)`, foto con velo crema al 42 %, frase en negro: primera línea Archivo 800, segunda Instrument Serif itálica. La imagen se acerca levemente al entrar (escala 1,08 → 1 en 1,6 s). |
| Cinta de clientes | Logos en gris, bucle continuo de 46 s. Alto de cada logo: `clamp(30px, 46 / √(proporción / 2,2), 64px)`, escala 0,75 en móvil. Opacidad 0,85 (1 al pasar el cursor). El segundo juego duplicado lleva `aria-hidden`. |
| Contacto (título) | «Cuéntanos» ocupa exactamente el ancho del contenedor: el tamaño se calcula en el navegador midiendo la palabra (se recalcula al cambiar el tamaño de la ventana y al cargar las fuentes). |
| Botón «volver» | Cada 7 s, el círculo de la flecha se pone amarillo medio segundo y vuelve a crema. Se detiene al pasar el cursor. |
| Indicador de scroll | Línea vertical fina con punta de flecha, fija abajo al centro, con `mix-blend-mode: difference` (se ve blanca sobre oscuro y negra sobre claro). Un trazo la recorre cada 2,4 s. Se oculta en la parte final de la página y con el perfil de socio abierto. Al hacer clic baja 85 % de la pantalla. |
| Páginas de servicio | Misma plantilla que las páginas de caso (botón volver fijo, bloques con etiqueta a la izquierda). Preguntas frecuentes en acordeón nativo (`details`). |
| En cifras | Contadores que corren en secuencia; un punto amarillo salta en arco al final de cada número y deja un pulso que se repite cada 2,8 s. |
| Reconocimientos | Anillos que se dibujan; el premio destacado lleva el punto amarillo. |
| Socios | Entrada tipo diafragma (`clip-path` circular) escalonada, con acercamiento de la foto; iniciales en círculo negro que crece al final. Al pasar el cursor, trama invertida, letras que se separan y anillo amarillo que se dibuja. |
| Perfil de socio | Panel lateral (pantalla completa en móvil); cierra con ✕, Escape o clic fuera. Foco atrapado dentro mientras está abierto. En WordPress puede abrir el mismo panel o una página propia por socio. |
| Contacto | Sección amarilla; punto negro magnético junto al titular; cuatro vías en filas iguales con flecha en círculo. |
| Páginas internas | Botón «volver» fijo bajo el menú durante todo el scroll. |
| Cursor | Punto amarillo y anillo personalizados, solo en dispositivos con mouse. Nunca ocultar el cursor en dispositivos táctiles ni con teclado. |

# 8. Rendimiento, accesibilidad, SEO y medición

## 8.1 Metas de calidad

| Ámbito | Meta |
|---|---|
| Lighthouse (móvil) | Rendimiento ≥ 85, Accesibilidad ≥ 95, Buenas prácticas ≥ 95, SEO ≥ 95. |
| Core Web Vitals | LCP < 2,5 s, CLS < 0,1, INP < 200 ms. |
| Accesibilidad | WCAG 2.2 nivel AA: contraste mínimo 4,5:1 en texto, navegación completa con teclado, foco visible, textos alternativos, etiquetas en formularios. |
| Imágenes | WebP/AVIF, `srcset` por tamaño, carga diferida fuera de la primera pantalla. |

Estado medido en la maqueta: 1,16 MB de carga inicial, 60 fps en escritorio, 40 fps en móvil simulado con CPU 4 veces más lenta, sin errores de consola.

## 8.2 SEO

- Título y descripción por página; Open Graph con imagen de 1200 × 630 (por diseñar) por página y por caso.
- Datos estructurados `Organization` y `LocalBusiness` con la dirección y el correo de contacto.
- Un solo H1 por página. En el inicio, el titular debe leerse como «Nos encanta meternos en problemas» (en la maqueta se resolvió con `aria-label` y espacios entre líneas).
- Sitemap XML y alta en Google Search Console.
- Redirecciones 301 desde las URLs de la web actual de agencia.land que tengan tráfico.

## 8.3 Eventos de medición (GA4)

| Evento | Cuándo |
|---|---|
| `desafio_enviado` | Al enviar el campo del inicio (sin enviar el texto a GA4). |
| `respuesta_tipo` | Tipo de respuesta mostrada (diferenciación, medios, percepción, lanzamiento, interna, general). |
| `caso_abierto` | Al abrir un caso (parámetro: marca). |
| `perfil_socio` | Al abrir el perfil de un socio. |
| `contacto_clic` | Clic en cualquier vía de contacto o en «Hablemos». |
| `creador_postulacion` | Envío exitoso del formulario de creadores (sin datos personales). |

# 9. Datos personales y formularios

- **Guardar el desafío escrito en el inicio**, que hoy se pierde. Propuesta: bajo la respuesta, un campo opcional de correo («¿Quieres que te escribamos?»). El texto y el correo se guardan en WordPress y llegan a contacto@agencia.land.
- **Política de privacidad y aviso de cookies** antes de activar la medición. Chile tiene una nueva ley de protección de datos personales (Ley 21.719); su alcance debe revisarlo el asesor legal de LAND.
- **Autorización de las personas** que aparecen en la web: cada integrante del equipo debe aprobar su sobrenombre, cargo y foto.
- **Seguridad:** protección contra spam en formularios (reCAPTCHA o Turnstile), actualizaciones automáticas de seguridad y respaldo diario.

# 10. Pendientes de contenido (a cargo de LAND)

| # | Pendiente | Estado |
|---|---|---|
| 1 | Confirmar años de trayectoria: un Effie de 1996 implica más de 25 años desde el origen. | Por validar |
| 2 | Validar la lista de clientes de la cinta (18 marcas) y la autorización para mostrar cada logo, en especial las que ya no son clientes activos. | Por validar |
| 3 | Confirmar que los premios de Up Media se atribuyen a «LAND y sus agencias fundadoras». | Por validar |
| 4 | Escribir «El desafío» y «El hallazgo» de cada caso (requiere los briefs). | Pendiente |
| 5 | Fotos fijas en alta resolución de Cuprum y Lub (hoy son cuadros de video). | Pendiente |
| 6 | Validar cifras: ranking «Top 5» de Cuprum, medición de «empatía ×2» de Empresas Eléctricas, moneda de los $1.600 MM, si los 650 mil seguidores son personas únicas. | Por validar |
| 7 | Confirmar el nombre de campaña «#SigueLasSeñales» (Lub de Copec) y la mención del Presidente en Accenture. | Por validar |
| 8 | Correos de postulaciones y de prensa. | Pendiente |
| 9 | Enlace de YouTube. | Pendiente |
| 10 | Trayectoria, LinkedIn y correo de cada socio; validar con cada uno su pregunta. | Pendiente |
| 11 | Fotos del equipo con el mismo estilo (fondo, luz y encuadre) y autorización de cada persona. | Pendiente |
| 12 | Cargos de Mafe y Mario (Desarrollo); 6 personas por completar; sobrenombres duplicados («Seba» ×2 en Performance). | Pendiente |
| 13 | Nombres y coordenadas de 3 imágenes satelitales (Caleta, Puerto, Glaciar) y licencia de uso de las 7 (se recomienda Copernicus o Landsat). | Pendiente |
| 14 | Logos vectoriales de Agunsa y Help Rescate (los actuales son de baja resolución y se ven pixelados en pantallas grandes). | Pendiente |
| 15 | Decidir si «Agendar una conversación» conecta con un calendario real o se cambia por «Escríbenos». | Por decidir |
| 16 | Imagen para compartir en redes (Open Graph, 1200 × 630). | Pendiente |
| 17 | Validación legal de los textos de consentimiento del formulario de creadores y de la política de privacidad. | Pendiente |
| 18 | Definir quién administra la base de creadores, sus estados y el plazo de retención de datos. | Por decidir |
| 19 | Validar casos, socios y equipo asignados a cada página de servicio; completar Estrategia, Medios y Tecnología. | Pendiente |
| 20 | Investigación de palabras clave por servicio y redacción de 3 a 5 preguntas frecuentes por página. | Pendiente |
| 21 | Detalle de una línea por cada servicio listado en las páginas de servicio. | Pendiente |
| 22 | Licencia de uso de la imagen satelital de la pausa 1 (Santiago). | Pendiente |
| 23 | Revisión de redacción de los textos de Social Media; asignar casos y socio a esa página. | Pendiente |
| 24 | Validar el morado #9B30FF como acento oficial de la red de creadores e incorporarlo al sistema de marca. | Por decidir |
| 25 | Autorización de las personas que aparecen en las fotos de la oficina. | Pendiente |
| 26 | Derechos de la foto de creadores (se ve un producto de marca). | Pendiente |
| 27 | Foto propia del war room para Performance (hoy Estrategia y Performance salen de una misma foto). | Opcional |

# 11. Criterios de aceptación

- [ ] El diseño coincide con la maqueta en escritorio (1440 px), tablet (768 px) y móvil (390 px).
- [ ] Todo el contenido de `contenido.json` está cargado y es editable desde el administrador.
- [ ] Una persona de LAND puede crear un caso nuevo con imágenes y cifras, y aparece en el inicio con el efecto de trama sin ayuda de desarrollo.
- [ ] La cinta de clientes, el título de contacto ajustado al ancho, las pausas y el indicador de scroll se comportan como en la maqueta.
- [ ] Las páginas de servicio muestran sus casos y personas según las relaciones, y ocultan los bloques vacíos.
- [ ] Cada página de servicio tiene título SEO, meta descripción y datos estructurados de preguntas frecuentes.
- [ ] Una persona de LAND puede agregar a alguien al equipo y queda en su área y en el orden correcto.
- [ ] Los apellidos del equipo no aparecen en el HTML ni en la API REST.
- [ ] Todas las animaciones respetan `prefers-reduced-motion`.
- [ ] Navegación completa con teclado, incluido el panel de perfil y el acordeón de áreas.
- [ ] Lighthouse y Core Web Vitals dentro de las metas de la sección 8.1.
- [ ] Ningún enlace lleva a `#` ni a una sección equivocada; los pendientes se ocultan en vez de mostrarse vacíos.
- [ ] El formulario guarda los datos, avisa a contacto@agencia.land y está protegido contra spam.
- [ ] Las postulaciones de creadores quedan en una base filtrable y exportable, con el consentimiento registrado, y no son accesibles públicamente.
- [ ] Política de privacidad publicada y aviso de cookies activo antes de la medición.
- [ ] Probado en Chrome, Safari (incluido iOS), Firefox y Edge en sus últimas versiones.
- [ ] Respaldo y entorno de pruebas (staging) disponibles antes del paso a producción.

# 12. Entregables que se esperan de desarrollo

1. Plan de trabajo con fechas y entorno de pruebas accesible para LAND.
2. Tema a medida en un repositorio Git, con instrucciones de instalación.
3. Exportación de los grupos de campos ACF (JSON) versionada en el repositorio.
4. Contenido cargado desde `contenido.json`.
5. Manual breve de edición para el equipo de LAND (cómo crear un caso, una persona, cambiar textos y corchetes).
6. Informe de Lighthouse y de pruebas en navegadores al cierre.
