"""Kairox AI — app web (Streamlit). Páginas: Inicio, Analizar empresa (1 Datos -> 2 Resultado) y Modelo."""
import html
import sys
import time
from pathlib import Path

# La app agrega src/ a sys.path (no se usa pip install -e .)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np  # noqa: E402
import streamlit as st  # noqa: E402

from kairox import ejemplos, modelo  # noqa: E402
from kairox.explicacion import explicar  # noqa: E402
from kairox.indicadores import (  # noqa: E402
    CIFRAS_BALANCE, CIFRAS_ENTRADA, CIFRAS_RESULTADOS, ETIQUETAS_CIFRAS, INDICADORES,
    VARIABLES_MODELO, calcular_variables)
from kairox.validaciones import leer_csv, validar_cifras  # noqa: E402
import importlib  # noqa: E402

import estilos  # noqa: E402
import paginas  # noqa: E402

# Streamlit conserva en memoria los módulos importados mientras el servidor sigue vivo:
# al actualizar el repositorio, Streamlit Cloud vuelve a ejecutar app.py pero reutiliza
# las versiones viejas de estilos.py y paginas.py. Se recargan en cada ejecución para que
# los cambios de diseño se vean sin reiniciar el servidor (cuesta milisegundos).
estilos = importlib.reload(estilos)
paginas = importlib.reload(paginas)
CSS, LOGO, icono = estilos.CSS, estilos.LOGO, estilos.icono

st.set_page_config(page_title="Kairox AI", page_icon="📈", layout="wide")


@st.cache_resource
def modelo_cargado():
    return modelo.cargar_modelo()


st.markdown(CSS, unsafe_allow_html=True)


def esc(texto):
    return html.escape(str(texto))


def fmt(valor):
    """Formato de una cifra o indicador; '—' si falta el dato."""
    if valor is None or (isinstance(valor, float) and np.isnan(valor)):
        return "—"
    v = float(valor)
    if v == 0:
        return "0"
    if abs(v) >= 100:
        return f"{v:,.1f}"
    if abs(v) >= 0.001:
        return f"{v:.3f}"
    return f"{v:.2e}"


# ----------------------------------------------------------------------------- estado
ESTADO = st.session_state
for clave, defecto in {"pagina": "Inicio", "origen": "Ninguna", "caso": None, "base": None, "analizado": False,
                       "archivo_id": None, "mensajes_csv": [], "vista": "datos"}.items():
    ESTADO.setdefault(clave, defecto)
# Streamlit borra el estado de los campos que no se dibujan en una ejecución (por ejemplo, en la
# vista Resultado). Reasignarlo al inicio lo conserva y las cifras no se pierden al cambiar de vista.
for _k in CIFRAS_ENTRADA:
    ESTADO[f"in_{_k}"] = ESTADO.get(f"in_{_k}")


def _poner_cifras(cifras):
    for k in CIFRAS_ENTRADA:
        v = cifras.get(k)
        ESTADO[f"in_{k}"] = None if v is None or (isinstance(v, float) and np.isnan(v)) else float(v)


def cargar_ejemplo(indice):
    """Un clic: carga las 16 cifras del caso y muestra sus datos preliminares; el análisis se pide aparte."""
    fila = ejemplos.cargar_ejemplos().iloc[indice]
    cifras = ejemplos.cifras_de(fila)
    _poner_cifras(cifras)
    ESTADO.update(origen=f"Empresa de ejemplo ({fila['tipo']})", base=dict(cifras), analizado=False, vista="datos",
                  caso={"tipo": fila["tipo"], "riesgo_real": int(fila["riesgo_real"]),
                        "empresa": fila["empresa"], "anio": int(fila["anio"])})


def limpiar():
    _poner_cifras({})
    ESTADO.update(origen="Ninguna", caso=None, base=None, analizado=False, mensajes_csv=[], vista="datos")


def pedir_analisis():
    ESTADO.update(analizado=True, vista="resultado")


def ver(vista):
    """Pasos 1 Datos / 2 Resultado. El resultado solo se abre si ya se analizó una empresa."""
    if vista == "datos" or ESTADO["analizado"]:
        ESTADO["vista"] = vista


def texto_origen_editado():
    """Origen mostrado cuando se editaron cifras que partieron de un ejemplo.

    «acierto», «falsa alarma» y «caso no detectado» describen el desenlace del caso original y no aplican a
    cifras modificadas. Solo cambia el texto que se muestra; ESTADO["origen"] no se toca.
    """
    caso_base = ESTADO["caso"]
    return f'a partir de {caso_base["empresa"]}, {caso_base["anio"]}, con cifras modificadas'


def vista_previa(detalle):
    """Cuadro de datos preliminares: las 16 cifras cargadas, antes de analizar la empresa."""
    tarjetas = "".join(
        f'<div class="kx-ind"><div class="a"><em>{esc(ETIQUETAS_CIFRAS[k])}</em>'
        f'<b class="kx-num">{fmt(cifras[k])}</b></div></div>' for k in CIFRAS_ENTRADA)
    st.markdown(
        f'<div class="kx-panel"><div class="kx-cab-panel"><h3>Datos preliminares</h3>'
        f'<span class="kx-nota">{esc(detalle)} · {cargadas} de {len(CIFRAS_ENTRADA)} cifras cargadas · '
        f'millones de dólares</span></div><div class="kx-grid">{tarjetas}</div></div>', unsafe_allow_html=True)


def ir(pagina):
    """Cambia de página. Al salir de Analizar se descartan los datos cargados: al volver se parte de cero."""
    if ESTADO["pagina"] == "Analizar" and pagina != "Analizar":
        limpiar()
        ESTADO["archivo_id"] = None
    ESTADO["pagina"] = pagina


# ----------------------------------------------------------------------------- navegación
PAGINAS = ("Inicio", "Analizar", "Modelo")
if ESTADO["pagina"] not in PAGINAS:
    ESTADO["pagina"] = "Inicio"

# Logo superior: solo se ve en celular (en escritorio y tableta el logo va dentro de la barra de navegación)
st.markdown(f'<div class="kx-topbar">{LOGO}</div>', unsafe_allow_html=True)

with st.container(key="nav"):
    columnas = st.columns([4, 1, 1, 1], vertical_alignment="center")
    columnas[0].markdown(LOGO, unsafe_allow_html=True)
    for col, p in zip(columnas[1:], PAGINAS):
        estado_nav = "on" if ESTADO["pagina"] == p else "off"
        col.button(p, key=f"nav_{estado_nav}_{p}", on_click=ir, args=(p,), use_container_width=True)

pagina = ESTADO["pagina"]
if pagina == "Inicio":
    paginas.inicio(ir)
    st.stop()
if pagina == "Modelo":
    _pipe, _meta, _ = modelo_cargado()
    paginas.modelo_pagina(modelo.importancias(_pipe, _meta), _meta["umbral_decision"])
    st.stop()

# ----------------------------------------------------------------------------- analizar
# Cifras activas = campos manuales (fuente única de verdad)
cifras = {k: ESTADO.get(f"in_{k}") for k in CIFRAS_ENTRADA}
editado = ESTADO["base"] is not None and any(cifras[k] != ESTADO["base"][k] for k in CIFRAS_ENTRADA)
variables = calcular_variables(cifras)
validacion = validar_cifras(cifras)
cargadas = sum(1 for k in CIFRAS_ENTRADA if cifras[k] is not None)

hay_resultado = ESTADO["analizado"] and not validacion["bloqueos"]
if not hay_resultado:
    ESTADO["vista"] = "datos"
vista = ESTADO["vista"]

st.markdown('<span class="kx-pagina-analizar"></span>', unsafe_allow_html=True)
# Pasos: 1 Datos siempre disponible; 2 Resultado solo después de analizar una empresa
with st.container(key="pasos"):
    p1, p2, _ = st.columns([1, 1.2, 4])
    p1.button("1 · Datos", key=f"paso_{'on' if vista == 'datos' else 'off'}_datos", on_click=ver,
              args=("datos",), use_container_width=True)
    p2.button("2 · Resultado", key=f"paso_{'on' if vista == 'resultado' else 'off'}_resultado", on_click=ver,
              args=("resultado",), disabled=not hay_resultado, use_container_width=True,
              help=None if hay_resultado else "Disponible después de analizar una empresa.")

# ----------------------------------------------------------------------------- paso 1: datos
if vista == "datos":
    st.markdown('<h1 class="kx-h1 kx-h1-analizar">Carga los datos de la empresa</h1>', unsafe_allow_html=True)

    tab_ej, tab_arch, tab_man = st.tabs([":material/bolt: Empresa de ejemplo", ":material/upload: Subir archivo",
                                         ":material/edit: Ingresar manualmente"])

    with tab_ej:
        st.caption("Tres casos reales del conjunto de prueba, con un clic.")
        casos = ejemplos.cargar_ejemplos()
        for col, (i, fila) in zip(st.columns(len(casos), gap="medium"), casos.iterrows()):
            caso_activo = ESTADO["caso"]
            elegido = (caso_activo is not None and caso_activo["empresa"] == fila["empresa"]
                       and caso_activo["anio"] == int(fila["anio"]))
            # el botón del ejemplo mostrado se pinta con el color primario (relleno), como la pestaña activa
            col.button(f"{fila['tipo'].capitalize()} — {fila['empresa']}, {int(fila['anio'])}",
                       key=f"ej_{i + 1}", on_click=cargar_ejemplo, args=(i,), use_container_width=True,
                       type="primary" if elegido else "secondary")
        if ESTADO["origen"].startswith("Empresa de ejemplo") and ESTADO["caso"] is not None:
            if editado:
                vista_previa(f'Ingreso manual · {texto_origen_editado()}')
            else:
                vista_previa(f'{ESTADO["origen"]} · {ESTADO["caso"]["empresa"]}, {ESTADO["caso"]["anio"]}')

    with tab_arch:
        st.caption("CSV con las 16 cifras de la empresa, en millones de dólares (solo se usa la primera fila).")
        st.download_button("Descargar plantilla CSV", data=ejemplos.contenido_plantilla(),
                           file_name="plantilla_empresa.csv", mime="text/csv", key="descarga_plantilla")
        archivo = st.file_uploader("Archivo CSV", type=["csv"], key="subida")
        if archivo is not None and ESTADO["archivo_id"] != archivo.file_id:
            cifras_csv, mensajes = leer_csv(archivo)
            _poner_cifras(cifras_csv)
            ESTADO.update(origen=f"Archivo ({archivo.name})", base=None, caso=None, analizado=False,
                          archivo_id=archivo.file_id, mensajes_csv=mensajes)
            st.rerun()  # las cifras activas se calcularon arriba con los datos anteriores: se recalcula todo
        for m in ESTADO["mensajes_csv"]:
            st.markdown(f'<div class="kx-aviso">{esc(m)}</div>', unsafe_allow_html=True)
        if ESTADO["origen"].startswith("Archivo"):
            vista_previa(ESTADO["origen"])

    with tab_man:
        st.caption("Cifras del balance y de resultados, en millones de dólares. Un campo vacío es un dato faltante.")
        for col_s, (titulo, claves) in zip(st.columns(2, gap="large"), (("Balance general", CIFRAS_BALANCE),
                                                           ("Estado de resultados", CIFRAS_RESULTADOS))):
            with col_s:
                with st.container(border=True):
                    st.markdown(f"**{titulo}**")
                    cols3 = st.columns(3, gap="medium")
                    for n, clave in enumerate(claves):
                        with cols3[n % 3]:
                            etiqueta = ETIQUETAS_CIFRAS[clave]
                            if clave == "ingresos_totales":
                                etiqueta += " (equivale a ventas netas)"
                            st.number_input(etiqueta, value=None, format="%.4f", key=f"in_{clave}")
        st.button("Limpiar cifras", key="limpiar", on_click=limpiar)

    # Con la pantalla vacía no se muestran avisos: aparecen en cuanto hay al menos una cifra cargada.
    # (El botón sigue desactivado mientras existan bloqueos.)
    if cargadas > 0:
        for b in validacion["bloqueos"]:
            st.markdown(f'<div class="kx-bloqueo">{esc(b)}</div>', unsafe_allow_html=True)
        for a in validacion["avisos"]:
            st.markdown(f'<div class="kx-aviso">{esc(a)}</div>', unsafe_allow_html=True)

    _, centro, _ = st.columns([1, 1, 1], gap="medium")
    centro.button("Analizar empresa →", key="analizar", type="primary", on_click=pedir_analisis,
                  disabled=bool(validacion["bloqueos"]), use_container_width=True)
    st.markdown('<p class="kx-nota kx-centro">La clasificación aplica el umbral de 0.50.</p>', unsafe_allow_html=True)

# ----------------------------------------------------------------------------- paso 2: resultado
if vista == "resultado":
    if editado and ESTADO["caso"] is not None:
        st.markdown(f'<p class="kx-nota kx-origen">Empresa analizada · origen: <b>Ingreso manual</b> · '
                    f'{esc(texto_origen_editado())}</p>', unsafe_allow_html=True)
    else:
        st.markdown(f'<p class="kx-nota kx-origen">Empresa analizada · origen: <b>{esc(ESTADO["origen"])}</b>'
                    f'{" (cifras modificadas)" if editado else ""}</p>', unsafe_allow_html=True)
    pipeline, metadatos, parametros = modelo_cargado()
    t0 = time.perf_counter()
    expl = explicar(variables, pipeline, metadatos, parametros)  # incluye el puntaje de la empresa
    puntaje = expl["puntaje"]
    umbral = metadatos["umbral_decision"]
    imp = modelo.importancias(pipeline, metadatos)
    tiempo = time.perf_counter() - t0
    riesgo = bool(modelo.clasificar(puntaje, umbral))
    color = "#A12A47" if riesgo else "#5B3DB5"
    etiqueta, clase = ("Riesgo crítico", "kx-riesgo") if riesgo else ("Inversión viable", "kx-viable")
    texto = (f"El puntaje supera el umbral de {umbral:.2f}. Conviene revisar con detalle la situación "
             "financiera antes de invertir." if riesgo else
             f"El puntaje se ubica por debajo del umbral de {umbral:.2f}. Esto no garantiza que la "
             "inversión sea segura.")
    ancho = min(max(puntaje, 0), 1) * 100

    # cada fila va en su contenedor para que sus dos tarjetas queden alineadas y de la misma altura
    col_a, col_b = st.container(key="res_fila1").columns(2, gap="large")
    with col_a:
        st.markdown(
            f'<div class="kx-card"><div class="kx-res">'
            f'<div class="kx-anillo" style="--p:{ancho:.1f}%;--c:{color}"><div class="kx-anillo-i">'
            f'<span class="kx-puntaje kx-num">{puntaje:.2f}</span><small>Puntaje de riesgo</small></div></div>'
            f'<div style="flex:1;min-width:200px"><span class="kx-etq {clase}">{etiqueta}</span>'
            f'<p style="margin:.7rem 0 0;font-size:.92rem">{esc(texto)}</p></div></div>'
            f'<div class="kx-barra"><div class="kx-punto" style="left:{ancho:.1f}%"></div>'
            f'<div class="kx-marca"><b>Umbral {umbral:.2f}</b></div></div>'
            f'<div class="kx-esc kx-num"><span>0.00</span><span>1.00</span></div></div>', unsafe_allow_html=True)
        caso = ESTADO["caso"]
        if caso is not None and not editado:
            st.markdown(f'<div class="kx-card"><p class="kx-nota" style="margin:0">{esc(ejemplos.rotulo(caso["tipo"]))}</p>'
                        f'<p style="margin:.3rem 0 0"><b>{esc(ejemplos.lo_que_ocurrio(caso["riesgo_real"]))}</b> '
                        f'({esc(caso["empresa"])}, {caso["anio"]}).</p></div>', unsafe_allow_html=True)
        elif caso is not None and editado:
            st.markdown('<p class="kx-nota">Las cifras fueron modificadas: el resultado ya no corresponde al '
                        'caso de ejemplo.</p>', unsafe_allow_html=True)
    with col_b:
        mayor = float(imp.iloc[0])
        barras = "".join(
            f'<div class="kx-var"><div class="a">{esc(INDICADORES[v][0])}<span>Esta empresa: '
            f'<b class="kx-num">{fmt(variables.iloc[0][v])}</b></span></div>'
            f'<div class="kx-pista"><i style="width:{imp[v] / mayor * 100:.0f}%"></i></div>'
            f'<span class="kx-nota">Importancia {imp[v]:.1f} % · {esc(INDICADORES[v][1])}</span></div>'
            for v in list(imp.index[:5]))
        st.markdown(f'<div class="kx-card"><h3>Variables que más usa el modelo</h3>'
                    f'<p class="kx-sub">Importancia global del modelo, igual para todas las empresas; a la derecha, '
                    f'el valor de esta empresa.</p>{barras}'
                    f'<p class="kx-nota" style="margin:.8rem 0 0">Estas cinco suman {imp.iloc[:5].sum():.1f} %. '
                    'La importancia no dice si un valor sube o baja el riesgo ni prueba causalidad.</p></div>',
                    unsafe_allow_html=True)

    col_c, col_d = st.container(key="res_fila2").columns(2, gap="large")
    with col_c:
        filas = ""
        for e in expl["efectos"]:
            if e["sin_dato"]:
                efecto = '<span class="kx-sin">sin dato</span>'
            elif e["direccion"] == "sin efecto":
                efecto = '<span class="kx-sin">sin efecto</span>'
            else:
                clase_e = "kx-sube" if e["efecto"] > 0 else "kx-baja"
                efecto = f'<span class="{clase_e} kx-num">{e["direccion"]} ({e["efecto"]:+.2f})</span>'
            filas += (f'<div class="kx-fila"><span>{esc(e["etiqueta"])} · valor de la empresa: '
                      f'<b class="kx-num">{fmt(e["valor"])}</b></span>{efecto}</div>')
        st.markdown(f'<div class="kx-card"><h3>Explicación individual</h3>{filas}'
                    f'<p class="kx-nota" style="margin:.6rem 0 0">{esc(expl["nota"])}</p></div>',
                    unsafe_allow_html=True)
    with col_d:
        st.markdown(
            '<div class="kx-leer"><h3>Cómo leer este resultado</h3><ul>'
            '<li>El puntaje indica riesgo relativo; no es la probabilidad real de que la empresa quiebre, porque '
            'SMOTE equilibra las clases y la probabilidad no está calibrada.</li>'
            '<li>Una clasificación de riesgo crítico es una alerta para revisar la empresa, no una conclusión.</li>'
            '<li>En la prueba con empresas que no vio al entrenar, el modelo detectó 4 de cada 10 observaciones de '
            'riesgo y solo una de cada siete alertas fue real (F1 0.205, lejos de la aspiración de 0.80).</li>'
            '<li>Las cifras que se ingresan se suponen veraces y completas; si faltan datos, se imputan con la '
            'mediana y el resultado es menos confiable.</li>'
            '<li>El análisis no define cuánto ni cuándo invertir, y no sustituye el criterio profesional.</li>'
            '</ul></div>', unsafe_allow_html=True)
    # Indicadores calculados (antes en Datos): los 17 valores de la empresa, incluidos los que no aparecen arriba
    tarjetas = "".join(
        f'<div class="kx-ind"><div class="a"><em>{esc(INDICADORES[v][0])}</em>'
        f'<b class="kx-num">{fmt(variables.iloc[0][v])}</b></div><small>{esc(INDICADORES[v][1])}</small></div>'
        for v in VARIABLES_MODELO)
    st.markdown(
        f'<div class="kx-panel"><div class="kx-cab-panel"><h3>Indicadores calculados</h3>'
        f'<span class="kx-nota">{cargadas} de {len(CIFRAS_ENTRADA)} cifras cargadas</span></div>'
        f'<div class="kx-grid">{tarjetas}</div>'
        '<p class="kx-nota" style="margin:.8rem 0 0">Un indicador sin dato (—) se reemplaza con la mediana del '
        'entrenamiento. Los valores extremos se recortan a los percentiles 1 % y 99 % observados al entrenar. '
        'Si es el primer año, el crecimiento de ingresos queda sin dato.</p></div>', unsafe_allow_html=True)
    st.markdown(f'<p class="kx-nota">Tiempo de cálculo de la última predicción: '
                f'<b class="kx-num">{tiempo:.3f} s</b></p>', unsafe_allow_html=True)
    f1, _ = st.columns([1.2, 5], gap="medium")
    f1.button("← Volver a los datos", key="cambiar_datos", on_click=ver, args=("datos",), use_container_width=True)

paginas.pie()
