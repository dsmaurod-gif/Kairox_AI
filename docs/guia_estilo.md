# Guía de estilo — Kairox AI

La app reproduce el flujo y el aspecto del prototipo de diseño, sin necesidad de coincidir al píxel. El producto se llama **Kairox AI** (el prototipo decía «Investia AI»). Todo el texto de la interfaz va en español, en tono académico y formal.

## Tipografía

- **Plus Jakarta Sans** (400–800) para texto y títulos y **JetBrains Mono** para cifras y etiquetas, cargadas desde Google Fonts en `app/estilos.py`. Si la carga falla, la interfaz usa las tipografías del sistema.

## Colores

| Uso | Valor |
|---|---|
| Primario | `#5B3DB5` (hover `#47299A`) |
| Acento (solo títulos grandes y gráficos) | `#8A64DB` |
| Fondos | `#EDE6FB`, `#F1ECFB`, `#F8F5FE` |
| Bordes | `#E9E1F8`, `#CDBEF0` |
| Texto | `#1B1340` (secundarios `#4A4568`, `#5A5578`, `#6B6688`) |
| Riesgo | fondo `#FBE3E8`, texto `#8E1F3A`, barra `#A12A47` |
| Viable | fondo `#DDF3E1`, texto `#17612F` |
| Avisos | fondo `#FFF6DC`, borde `#F1DFA3`, texto `#5C4707` |

## Forma y accesibilidad

- Tarjetas con radio de 18 a 24 px; botones con radio de 12 a 14 px.
- Controles de al menos 44 px de alto.
- Foco visible de 3 px en `#8A64DB`.
- Diseño legible en celular: en pantallas estrechas el contenido pasa a una columna. La tercera pestaña de entrada («Ingresar manualmente») puede desplazarse horizontalmente en pantallas muy pequeñas; se aceptó para conservar la etiqueta de la especificación.
- Botón desactivado con contraste suficiente (fondo `#CDBEF0`, texto `#4A4568`).

## Contenido y lenguaje

- El puntaje se muestra en escala 0–1 con dos decimales y umbral 0.50. **Nunca** se presenta como porcentaje ni se llama «probabilidad».
- No se prometen exactitud ni frases del tipo «decisiones más seguras».
- Las únicas cifras de desempeño permitidas en la interfaz son las medidas en la prueba: F1 0.205 (IC 95 %: 0.170–0.238), recall 0.388 (0.334–0.443), precisión 0.139, PR-AUC 0.135 (referencia sin capacidad predictiva: 0.067) y umbral 0.50. La meta de F1 0.80 es una aspiración no alcanzada.
- La configuración del tema está en `.streamlit/config.toml`; el CSS adicional, en `app/app.py`.

## Estructura de la interfaz (rediseño)

- Tres páginas con barra superior: **Inicio**, **Analizar** y **Modelo** (título «Funcionamiento»; pestañas Rendimiento, Variables y Proceso). Cada página cierra con una franja morada que lleva el ícono de Kairox AI.
- Estilos e íconos en `app/estilos.py`; páginas informativas en `app/paginas.py`; flujo de análisis en `app/app.py`.
- El puntaje se muestra siempre en escala 0–1, nunca como porcentaje ni probabilidad.

## Adaptación móvil (≤ 640 px)

Todo el CSS móvil está en un único bloque `@media (max-width:640px)` al final de `app/estilos.py`. Escritorio (≥ 1025 px) y tableta (641–1024 px) no cambian; fuera de la media query solo se oculta el logo superior (`.kx-topbar`) y la nota exclusiva de celular (`.kx-solo-movil`).

- **Navegación:** logo centrado arriba (`.kx-topbar`) y barra inferior fija con Inicio / Analizar / Modelo (ícono arriba, texto abajo, pestaña activa con fondo `--suave`). El contenido deja 6.4 rem libres abajo para que la barra no tape nada.
- **Escalas:** título de página 1.45 rem; título de Inicio 1.95 rem; márgenes laterales de 0.9 rem; tarjetas con radio de 18 a 20 px.
- **Tamaños de toque:** botones y campos de 48 px de alto (mínimo 44 px, incluidos «+» y «−» de los campos numéricos); campos con fuente de 16 px para evitar el zoom automático de iOS.
- **Analizar:** pasos «1 · Datos / 2 · Resultado» como control segmentado; las tres opciones de carga en una sola fila (ícono arriba, texto en dos líneas), por lo que la pestaña «Ingresar manualmente» ya no se desplaza; ejemplos apilados; «Datos preliminares» e «Indicadores calculados» en 2 columnas (sin la fórmula).
- **Modelo:** pestañas en una fila; cuatro métricas en 2×2; la tabla de categorías pasa a una tarjeta por categoría (cada `<td>` lleva `data-label`); la matriz de confusión conserva su 2×2 con letra menor; la descripción de cada variable se abre como panel inferior al tocar su nombre.
- **Selectores de Streamlit 1.67 que difieren de la maqueta:** `h1.kx-h1` (la regla de `h1` de Streamlit gana a `.kx-h1`), `[data-testid="stNumberInputContainer"]` y `[data-testid="stNumberInputField"]` (los campos numéricos ya no usan `data-baseweb`), `p` dentro de `[role="tab"]` (el ícono y el texto de cada pestaña viven en un `<p>`), `[data-testid="stHeaderActionElements"]` (ancla de los títulos, oculta en móvil) y los botones envueltos en tooltip (el de «2 · Resultado» desactivado), que no cuelgan directamente de `.stButton`.
- Contenido y reglas de lenguaje: sin cambios (puntaje en escala 0–1, nunca como porcentaje ni «probabilidad»).
