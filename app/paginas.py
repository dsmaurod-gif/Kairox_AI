"""Páginas informativas de Kairox AI: Inicio, Modelo y Proyecto."""
import base64
import html
from functools import lru_cache
from pathlib import Path

import streamlit as st

from estilos import LOGO, icono
from kairox.indicadores import INDICADORES

@lru_cache(maxsize=1)
def _mascota():
    datos = (Path(__file__).parent / "assets" / "mascota.webp").read_bytes()
    return "data:image/webp;base64," + base64.b64encode(datos).decode()


REPO = "https://github.com/dsmaurod-gif/Kairox_AI"


def _md(texto):
    st.markdown(texto, unsafe_allow_html=True)


def _cabecera(sobre, titulo, texto=""):
    _md(f'<p class="kx-sobre">{sobre}</p><h1 class="kx-h1" style="margin-top:0">{titulo}</h1>'
        + (f'<p class="kx-lead">{texto}</p>' if texto else ""))


def pie():
    _md('<div class="kx-pie">Kairox AI · Proyecto académico UPAO, Inteligencia Artificial: Principios y Técnicas, 2026-20 · '
        'Herramienta de apoyo; no constituye asesoría financiera.</div>')


# ----------------------------------------------------------------------------- inicio
def inicio(ir):
    c_txt, c_viz = st.columns([1, 1], gap="large", vertical_alignment="center")
    with c_txt:
        _md('<span class="kx-chip">✦ IA para decisiones de inversión</span>'
            '<h1 class="kx-h1" style="margin-top:1rem">Evalúa la viabilidad de inversión de una empresa con '
            '<em>Inteligencia Artificial</em></h1>'
            '<p class="kx-lead">Ingresa los indicadores financieros y obtén un puntaje de riesgo, junto con las '
            'variables que más influyen en la clasificación.</p>')
        b1, b2, _ = st.columns([1.3, 1.2, 1.5])
        b1.button("Analizar empresa →", key="inicio_analizar", type="primary", on_click=ir, args=("Analizar",),
                  use_container_width=True)
        b2.button(":material/play_circle: Ver el modelo", key="inicio_modelo", on_click=ir, args=("Modelo",),
                  use_container_width=True)
    with c_viz:
        _md('<div class="kx-orb"><div class="c2"></div>'
            f'<img class="mascota" src="{_mascota()}" alt="">'
            '<div class="tarjeta"><div class="tt">Resultado del análisis</div><div class="fila">'
            '<div class="kx-mini-anillo"><div class="kx-num">0.34<small>Puntaje de riesgo</small></div></div>'
            '<div class="pistas"><span class="kx-etq kx-viable" style="font-size:.85rem">✓ Inversión viable</span>'
            '<span>Deuda de largo plazo / activos</span><div class="kx-pista"><i style="width:80%"></i></div>'
            '<span>Tamaño de la empresa</span><div class="kx-pista"><i style="width:60%"></i></div>'
            '<span>Valor de mercado / pasivos</span><div class="kx-pista"><i style="width:45%"></i></div></div></div></div>'
            '<span class="ilus">Ilustración: no es un resultado real.</span></div>')

    def feat(ic, t, d):
        return f'<div class="kx-card kx-feat">{icono(ic)}<div><b>{t}</b><span>{d}</span></div></div>'

    _md('<div class="kx-trio">'
        + feat("capas", "Predicción de apoyo", "Random Forest entrenado con 78,682 observaciones anuales de "
               "empresas reales.")
        + feat("barras", "Análisis integral", "17 indicadores de liquidez, solvencia, rentabilidad, mercado y tamaño.")
        + feat("rayo", "Resultado en segundos", "Clasificación inmediata, con las variables que más influyeron.")
        + '</div>')

    def paso(n, ic, t, d):
        return f'<div class="kx-card">{icono(ic)}<div><span class="num">{n}</span><h4>{t}</h4><p class="t">{d}</p></div></div>'

    _md('<div class="kx-titulo-lineas"><i></i><h2>¿Cómo funciona?</h2><i></i></div><div class="kx-flujo">'
        + paso("01", "base", "Ingresa los indicadores", "Elige un ejemplo, sube un CSV o escribe las 16 cifras.")
        + '<span class="flecha">→</span>'
        + paso("02", "engranaje", "El modelo los procesa", "Limpia los datos y el Random Forest calcula el puntaje.")
        + '<span class="flecha">→</span>'
        + paso("03", "barras", "Revisa y decide", "Clasificación, puntaje y variables relevantes para contrastar con tu criterio.")
        + '</div>')

    def cifra(ic, n, t):
        return f'<div class="kx-cifra">{icono(ic)}<div><b class="kx-num">{n}</b><span>{t}</span></div></div>'

    def nota(ic, t, d, clase=""):
        return f'<div class="kx-card kx-nota-card {clase}">{icono(ic)}<div><h4>{t}</h4><p class="t">{d}</p></div></div>'

    _md('<p class="kx-sobre" style="margin-top:2rem">Transparencia</p>'
        '<h2 class="kx-h2" style="margin-top:0">Lo que el modelo <em style="font-style:normal;color:var(--prim)">hace bien</em> y lo que no</h2>'
        '<div class="kx-cifras">'
        + cifra("capas", "17", "indicadores financieros") + cifra("usuarios", "8,971", "empresas, de 1999 a 2018")
        + cifra("objetivo", "0.388", "de recall: detecta 4 de cada 10 casos de riesgo")
        + cifra("tendencia", "0.205", "de F1, lejos de la aspiración de 0.80") + '</div><div class="kx-trio">'
        + nota("check", "Apoyo, no veredicto", "Complementa el análisis financiero. No decide por ti ni sustituye el criterio profesional.", "kx-t-ok")
        + nota("triangulo", "Genera falsas alarmas", "Por cada caso de riesgo detectado, el modelo señala unas seis empresas viables como riesgosas.", "kx-t-av")
        + nota("info", "Un puntaje, no una probabilidad", "El número indica riesgo relativo; no equivale a la probabilidad real de que una empresa quiebre.")
        + '</div>')
    st.button("Ver métricas del modelo →", key="inicio_metricas", on_click=ir, args=("Modelo",))
    pie()


# ----------------------------------------------------------------------------- modelo
def _estado(clave):
    clase, texto = {"ok": ("kx-e-ok", "Cumplido"), "par": ("kx-e-par", "Parcial"), "no": ("kx-e-no", "No alcanzado"),
                    "resp": ("kx-e-par", "Respaldo parcial"), "ne": ("kx-e-ne", "No evaluado")}[clave]
    return f'<span class="kx-est {clase}">{texto}</span>'


REQUISITOS = [
    ("RF01", "Carga de datos", "ok", "Empresa de ejemplo, archivo CSV o ingreso manual."),
    ("RF02", "Preprocesamiento", "ok", "Pestaña Proceso: imputación, winsorización y escalado."),
    ("RF03", "Tratamiento del desbalance", "ok", "Pestaña Proceso: SMOTE solo al entrenar."),
    ("RF04", "División estratificada", "ok", "Pestaña Proceso: partición por empresa, 80 % / 20 %."),
    ("RF05", "Entrenamiento de modelos", "ok", "Se hizo en Colab; el sitio muestra el resultado."),
    ("RF06", "Comparación de modelos", "ok", "Tres algoritmos comparados en Colab."),
    ("RF07", "Matriz de confusión y métricas", "ok", "Pestaña Rendimiento: matriz, métricas por categoría y PR-AUC."),
    ("RF08", "Predicción de viabilidad", "ok", "Página Analizar: el modelo guardado clasifica con el umbral 0.50."),
    ("RF09", "Variables relevantes", "ok", "Pestaña Variables: importancia global del Random Forest."),
    ("RF10", "Presentación de resultados", "ok", "Puntaje, clasificación, variables globales y explicación individual."),
    ("RF11", "Persistencia del modelo", "ok", "Pestaña Proceso: el modelo se carga, no se reentrena."),
    ("RNF01", "F1 aspiracional de 0.80", "no", "Pestaña Rendimiento: 0.205 frente a 0.80, a la vista."),
    ("RNF02", "Interpretación", "ok", "Importancia global y explicación individual aproximada, sin causalidad."),
    ("RNF03", "Clasificar en menos de 5 s", "ok", "Mediana 0.068 s y máximo 0.083 s medidos en Colab."),
    ("RNF04", "Confiabilidad", "resp", "El formulario valida cifras y avisa de datos fuera de condiciones."),
    ("RNF05", "Reproducibilidad", "resp", "Semilla 42; no se repitió el entrenamiento completo."),
    ("RNF06", "Usabilidad", "ne", "Falta probar con usuarios sin formación técnica."),
]


def modelo_pagina(imp, umbral):
    _cabecera("Transparencia", "Qué tan bien funciona el modelo, con cifras reales",
              "Resultados sobre empresas que el modelo nunca vio al entrenar: 15,742 observaciones de 1,794 empresas, "
              "124 de ellas pasaron a riesgo crítico.")
    t1, t2, t3, t4 = st.tabs(["Rendimiento", "Variables", "Proceso", "Requisitos"])

    with t1:
        _md('<div class="kx-cifras">'
            '<div class="kx-cifra"><span>F1-score (riesgo)</span><b class="kx-num">0.205</b><span>IC 95 %: 0.170–0.238</span></div>'
            '<div class="kx-cifra"><span>Recall (riesgo)</span><b class="kx-num">0.388</b><span>IC 95 %: 0.334–0.443</span></div>'
            '<div class="kx-cifra"><span>Precisión (riesgo)</span><b class="kx-num">0.139</b><span>Una de cada siete alertas es real</span></div>'
            '<div class="kx-cifra"><span>PR-AUC</span><b class="kx-num">0.135</b><span>Sin capacidad predictiva: 0.067</span></div></div>'
            '<div class="kx-meta"><h3>Meta de desempeño (RNF01): no alcanzada <span class="kx-tag">Aspiración, no garantía</span></h3>'
            '<p style="margin:.2rem 0 0;font-size:.92rem">El requisito plantea aspirar a un F1-score de 0.80 con prioridad en el '
            'recall de la categoría de riesgo crítico. En la prueba el modelo obtuvo 0.205. Por eso el resultado debe leerse '
            'como una alerta para revisar, no como un veredicto.</p>'
            '<div class="kx-prog"><i style="width:20.5%"></i><u style="left:80%"></u></div>'
            '<div class="kx-esc kx-num" style="color:var(--av-t)"><span>0</span><span>0.205 obtenido · 0.80 meta</span><span>1</span></div></div>'
            '<div class="kx-dos"><div class="kx-card"><h3>Matriz de confusión (conjunto de prueba)</h3>'
            f'<p class="kx-sub">Umbral {umbral:.2f}. Número de observaciones anuales y, debajo, el porcentaje de su fila real.</p>'
            '<div class="kx-mat"><span></span><span style="text-align:center">Predicho: viable</span><span style="text-align:center">Predicho: riesgo</span>'
            '<span>Real: viable</span><div class="c kx-c-ok"><b class="kx-num">12,177</b><small>82.9 % · aciertos</small></div>'
            '<div class="c kx-c-mal"><b class="kx-num">2,516</b><small>17.1 % · falsas alarmas</small></div>'
            '<span>Real: riesgo</span><div class="c kx-c-mal"><b class="kx-num">642</b><small>61.2 % · no detectadas</small></div>'
            '<div class="c kx-c-det"><b class="kx-num">407</b><small>38.8 % · detectadas</small></div></div>'
            '<p class="kx-nota" style="margin-top:.8rem">De 1,049 observaciones de riesgo el modelo detectó 407. Además marcó 2,516 '
            'observaciones de empresas viables: unas seis falsas alarmas por cada caso detectado.</p></div>'
            '<div class="kx-card"><h3>Métricas por categoría</h3><table class="kx-tabla sin-codigo"><tr><th>Categoría</th><th>Precisión</th>'
            '<th>Recall</th><th>F1</th><th>Soporte</th></tr>'
            '<tr><td>Viable (0)</td><td class="kx-num">0.950</td><td class="kx-num">0.829</td><td class="kx-num">0.885</td><td class="kx-num">14,693</td></tr>'
            '<tr><td>Riesgo crítico (1)</td><td class="kx-num">0.139</td><td class="kx-num">0.388</td><td class="kx-num">0.205</td><td class="kx-num">1,049</td></tr></table>'
            '<p class="kx-nota" style="margin-top:.8rem">Exactitud global 0.799. No se usa para decidir: con 14 viables por cada caso de '
            'riesgo, declarar todo viable ya superaría el 93 %.</p>'
            '<div class="kx-var"><div class="a">PR-AUC del modelo<span class="kx-num">0.135</span></div><div class="kx-pista"><i style="width:13.5%"></i></div></div>'
            '<div class="kx-var"><div class="a">Sin capacidad predictiva<span class="kx-num">0.067</span></div><div class="kx-pista"><i style="width:6.7%;background:var(--claro)"></i></div></div>'
            '</div></div>'
            '<div class="kx-panel"><h3>Contexto y límites</h3><ul class="kx-nota" style="font-size:.9rem;line-height:1.7;margin:0;padding-left:1.1rem">'
            '<li>Validación cruzada del modelo final: F1 de 0.221 ± 0.035 y recall de 0.412, compatibles con la prueba.</li>'
            '<li>La probabilidad no está calibrada (SMOTE equilibra las clases): se lee como puntaje de riesgo relativo.</li>'
            '<li>Se divide por empresa para evitar fuga de información entre entrenamiento y prueba.</li></ul></div>')

    with t2:
        mayor = float(imp.iloc[0])
        barras = "".join(
            f'<div class="kx-var"><div class="a">{html.escape(INDICADORES[v][0])}<span class="kx-num">{p:.1f} %</span></div>'
            f'<div class="kx-pista"><i style="width:{p / mayor * 100:.0f}%"></i></div></div>' for v, p in imp.items())
        grupos = {"Liquidez": ["liquidez_corriente", "prueba_acida", "capital_trabajo_activos"],
                  "Solvencia": ["endeudamiento", "deuda_lp_activos", "utilidades_retenidas_activos"],
                  "Rentabilidad": ["ebit_activos", "roa", "margen_bruto", "margen_ebitda", "margen_neto"],
                  "Mercado y eficiencia": ["valor_mercado_pasivos", "rotacion_activos", "gastos_operativos_ingresos",
                                           "rotacion_cuentas_cobrar"],
                  "Crecimiento y tamaño": ["crecimiento_ingresos", "tamano_empresa"]}
        pastillas = "".join(
            f'<div class="kx-grupo">{g}</div><div class="kx-pastillas">'
            + "".join(f"<span>{html.escape(INDICADORES[v][0])}</span>" for v in vs) + "</div>"
            for g, vs in grupos.items())
        _md('<div class="kx-dos"><div class="kx-card"><h3>Variables que más usa el modelo</h3>'
            '<p class="kx-sub">Importancia global del Random Forest (promedio de 300 árboles). Las cinco primeras suman '
            f'{imp.iloc[:5].sum():.1f} %.</p>{barras}</div>'
            f'<div class="kx-panel"><h3>Los 17 indicadores</h3>{pastillas}'
            '<p class="kx-nota" style="margin-top:1rem">La importancia indica cuánto usa el modelo cada variable. No indica si '
            'aumenta o reduce el riesgo, no prueba causalidad y puede repartirse entre variables correlacionadas, como los '
            'márgenes.</p></div></div>')

    with t3:
        pasos = [("01", "17 indicadores", "Razones financieras y tamaño de la empresa."),
                 ("02", "Imputación", "Los faltantes se rellenan con la mediana."),
                 ("03", "Winsorización", "Los extremos se recortan entre los percentiles 1 % y 99 %."),
                 ("04", "Escalado robusto", "Las variables quedan en una escala comparable."),
                 ("05", "Random Forest", "300 árboles. SMOTE solo actúa al entrenar, no al clasificar."),
                 ("06", f"Umbral {umbral:.2f}", "Si el puntaje lo alcanza, la empresa se marca como riesgo crítico.")]
        tarjetas = "".join(f'<div><span class="kx-paso-n">{n}</span><b>{t}</b><span class="t">{d}</span></div>'
                           for n, t, d in pasos)
        ficha = [("Algoritmo", "Random Forest, 300 árboles"), ("Submuestra por árbol", "50 %"),
                 ("Mínimo por hoja", "20 observaciones"), ("Equilibrio de clases", "SMOTE 1.0, solo al entrenar"),
                 ("Variables de entrada", "17 (16 razones + tamaño)"), ("Umbral de decisión", f"{umbral:.2f}"),
                 ("Semilla", "42"), ("Entrenamiento", "62,940 obs. · 7,177 empresas"),
                 ("Tiempo de clasificación", "mediana 0.068 s · máx. 0.083 s"),
                 ("Archivos", "modelo_final.joblib y metadatos .json"),
                 ("Validación cruzada", "F1 0.221 ± 0.035 · recall 0.412"),
                 ("Datos", "78,682 obs. de 8,971 empresas (1999–2018)")]
        filas = "".join(f"<div><span>{k}</span><b>{v}</b></div>" for k, v in ficha)
        _md(f'<div class="kx-card"><h3>Qué ocurre con una empresa nueva</h3><div class="kx-pasos6">{tarjetas}</div></div>'
            f'<div class="kx-card"><h3>Ficha del modelo guardado</h3><div class="kx-ficha">{filas}</div>'
            '<p class="kx-nota" style="margin-top:.8rem">La partición es por empresa: 7,177 para entrenar y 1,794 para la prueba '
            'final, sin ninguna empresa compartida. El conjunto de prueba se usó una sola vez.</p></div>')

    with t4:
        filas = "".join(f"<tr><td>{r}</td><td>{n}</td><td>{_estado(e)}</td><td>{d}</td></tr>"
                        for r, n, e, d in REQUISITOS)
        _md('<div class="kx-card"><h3>Verificación de requisitos</h3><p class="kx-sub">Estado según la Tabla 14 del informe, '
            'con la columna final adaptada a esta aplicación.</p><div class="kx-scroll"><table class="kx-tabla"><tr><th>Req.</th>'
            f'<th>Requisito</th><th>Estado</th><th>En la aplicación</th></tr>{filas}</table></div></div>')
    pie()


# ----------------------------------------------------------------------------- proyecto
def proyecto():
    _cabecera("Despliegue", "Proyecto, código y ejecución",
              "Lo necesario para revisar, repetir y poner a funcionar el sistema.")

    def tabla(filas):
        return ('<table class="kx-tabla sin-codigo">'
                + "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in filas) + "</table>")

    def lista(items):
        return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

    def bloque(titulo, filas, lateral_t, lateral):
        _md(f'<div class="kx-dos"><div class="kx-card"><h3>{titulo}</h3>{tabla(filas)}</div>'
            f'<div class="kx-leer" style="margin:.5rem 0"><h3>{lateral_t}</h3>{lista(lateral)}</div></div>')

    enlace = f'<a href="{REPO}" target="_blank" rel="noopener">{REPO.split("//")[1]}</a>'
    t1, t2, t3 = st.tabs(["Documentación", "Código", "Ejecución y pruebas"])
    with t1:
        bloque("Documentación del proyecto", [
            ("Problema", "Clasificación binaria supervisada: 0 inversión viable, 1 riesgo crítico."),
            ("Datos", "American Companies Bankruptcy Prediction Dataset (Kaggle; Lombardo et al., 2022): "
                      "78,682 observaciones de 8,971 empresas."),
            ("Requisitos", "11 funcionales y 6 no funcionales, verificados en la pestaña Requisitos del modelo."),
            ("Resultados", "F1 0.205 y recall 0.388 en la prueba; la aspiración de 0.80 no se alcanza."),
            ("Repositorio", enlace)], "Qué incluye", [
            "Descripción del dominio y su alcance.", "Requisitos y su verificación.",
            "Limitaciones: puntaje no calibrado y causas del F1 bajo con respaldo desigual.",
            "Referencias en APA 7."])
    with t2:
        bloque("Código del sistema", [
            ("Cuaderno", f'<a href="{REPO}/tree/main/notebooks" target="_blank" rel="noopener">notebooks/</a> '
                         "(Google Colab, celdas numeradas)."),
            ("Preprocesamiento", "Imputación por mediana, winsorización 1 %–99 % y RobustScaler."),
            ("Partición", "StratifiedGroupKFold por empresa, 5 grupos, semilla 42: 80 % entrenamiento y 20 % prueba."),
            ("Modelado", "Regresión logística, Random Forest y HistGradientBoosting; SMOTE dentro de cada pliegue."),
            ("Evaluación", "Matriz de confusión, curva precisión-recall, importancia de variables y tiempo de clasificación.")],
            "Reglas del código", ["Todo experimento usa el mismo pipeline y la validación agrupada por empresa.",
                                  "Nada se ajusta con el conjunto de prueba.",
                                  "Para cargar el modelo hay que definir antes la clase Winsorizador."])
    with t3:
        bloque("Ejecución y pruebas", [
            ("Aplicación", "<code>streamlit run app/app.py</code> con las versiones de <code>requirements.txt</code> "
                           "(scikit-learn 1.6.1 exacta)."),
            ("Pruebas", "<code>pytest -q</code>: integridad del modelo, validaciones, rendimiento y app."),
            ("Rendimiento", "Clasificar una empresa: mediana 0.068 s y máximo 0.083 s (límite: 5 s)."),
            ("Reproducibilidad", "Semilla 42. Respaldo parcial: no se repitió el entrenamiento completo."),
            ("Entorno", "Google Colab gratuito (2 CPU); el entrenamiento final toma aproximadamente 1.5 minutos.")],
            "Pruebas pendientes", ["Repetir el entrenamiento completo para confirmar la reproducibilidad.",
                                   "Probar la interfaz con usuarios sin formación técnica (RNF06).",
                                   "Probar la aplicación con datos fuera de las condiciones del modelo."])
    pie()
