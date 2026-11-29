"""Pruebas de la app con streamlit.testing (sin navegador). No dependen de datos_locales/."""
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from kairox import ejemplos
from kairox.indicadores import CIFRAS_ENTRADA

RUTA_APP = str(Path(__file__).resolve().parents[1] / "app" / "app.py")


def _app(pagina="Analizar"):
    at = AppTest.from_file(RUTA_APP, default_timeout=60)
    at.session_state["pagina"] = pagina
    at.run()
    assert not at.exception
    return at


def _html(at):
    return "\n".join(m.value for m in at.markdown)


def test_carga_sin_excepciones_y_sin_resultado():
    at = _app()
    html = _html(at)
    assert "Kairox AI" in html and "Carga los datos de la empresa" in html
    assert "Para qué sirve y para qué no" not in html
    assert at.button(key="paso_off_resultado").disabled  # sin análisis no hay resultado
    assert "Puntaje de riesgo" not in html  # aún no se analizó
    assert at.button(key="analizar").disabled  # sin activo_total hay bloqueos
    # con la pantalla vacía no se muestran avisos ni bloqueos (limpia el orden visual)
    assert 'class="kx-bloqueo"' not in html and 'class="kx-aviso"' not in html
    assert "El activo total debe ser mayor que cero" not in html
    # en cuanto hay una cifra, los bloqueos y avisos aparecen
    at.number_input(key="in_inventario").set_value(5.0).run()
    html = _html(at)
    assert "El activo total debe ser mayor que cero" in html and "Faltan 15 de 16 cifras" in html
    assert at.button(key="analizar").disabled


@pytest.mark.parametrize("caso,etiqueta,ocurrio", [
    (1, "Riesgo crítico", "la empresa quebró"),
    (2, "Riesgo crítico", "la empresa no quebró"),
    (3, "Inversión viable", "la empresa quebró"),
])
def test_ejemplos_un_clic(caso, etiqueta, ocurrio):
    at = _app()
    at.button(key=f"ej_{caso}").click().run()
    assert not at.exception
    fila = ejemplos.cargar_ejemplos().iloc[caso - 1]
    # el clic solo carga los datos preliminares; el análisis se pide con «Analizar empresa»
    previa = _html(at)
    assert "Datos preliminares" in previa and "Puntaje de riesgo" not in previa
    assert at.button(key="paso_off_resultado").disabled
    at.button(key="analizar").click().run()
    assert not at.exception
    html = _html(at)
    assert f"{fila['puntaje_referencia']:.2f}" in html and etiqueta in html
    assert f"Lo que ocurrió: {ocurrio}" in html and ejemplos.rotulo(fila["tipo"]) in html
    # el desenlace va dentro de la línea de origen; ya no existe la tarjeta «Lo que ocurrió» como bloque aparte
    assert (f"origen: <b>Empresa de ejemplo ({fila['tipo']})</b> · {fila['empresa']}, {int(fila['anio'])} · "
            f"Lo que ocurrió: {ocurrio}") in html
    assert '<div class="kx-card"><p class="kx-nota" style="margin:0">' not in html
    for titulo in ("Explicación individual", "Variables que más usa el modelo", "Cómo leer este resultado"):
        assert titulo in html
    assert "Umbral 0.50" in html and "Variables que más usa el modelo" in html
    assert "Tiempo de cálculo de la última predicción" in html
    # el puntaje no se presenta como probabilidad ni como porcentaje
    assert "robabilidad real" in html and "% de probabilidad" not in html
    assert f"{fila['puntaje_referencia'] * 100:.0f} %" not in html


def test_campos_manuales_parten_del_ejemplo_y_editar_oculta_rotulo():
    at = _app()
    at.button(key="ej_1").click().run()
    at.button(key="analizar").click().run()
    sin_editar = _html(at)
    assert "Lo que ocurrió" in sin_editar
    # sin editar, el origen conserva el texto actual (con el desenlace del caso)
    assert "origen: <b>Empresa de ejemplo (acierto)</b>" in sin_editar
    assert "Ingreso manual" not in sin_editar and "con cifras modificadas" not in sin_editar
    at.button(key="paso_off_datos").click().run()
    assert at.number_input(key="in_activo_total").value == pytest.approx(18047.101)
    sin_editar_datos = _html(at)
    assert "Empresa de ejemplo (acierto) · C_333, 2009" in sin_editar_datos and "modificadas" not in sin_editar_datos
    at.number_input(key="in_activo_total").set_value(18000.0).run()
    editado = _html(at)
    assert not at.exception and "modificadas" in editado
    # en Datos: ingreso manual a partir del caso, sin la etiqueta del desenlace
    assert "Ingreso manual · a partir de C_333, 2009, con cifras modificadas" in editado
    assert "Empresa de ejemplo (acierto)" not in editado
    at.button(key="paso_off_resultado").click().run()
    html = _html(at)
    assert "Lo que ocurrió: la empresa" not in html and "modificadas" in html
    assert "Lo que ocurrió" not in html and ejemplos.rotulo("acierto") not in html  # sin desenlace con cifras editadas
    assert "Puntaje de riesgo" in html  # el resultado se recalcula
    # en Resultado: misma redacción, sin acierto / falsa alarma / no detectado
    assert "origen: <b>Ingreso manual</b> · a partir de C_333, 2009, con cifras modificadas" in html
    assert "Empresa de ejemplo (acierto)" not in html and "(acierto)" not in html
    assert "(falsa alarma)" not in html and "(caso no detectado)" not in html
    assert "Las cifras fueron modificadas: el resultado ya no corresponde al caso de ejemplo." in html


def test_bloqueo_desactiva_el_boton():
    at = _app()
    at.button(key="ej_1").click().run()
    assert not at.button(key="analizar").disabled
    at.number_input(key="in_activo_total").set_value(0.0).run()
    assert at.button(key="analizar").disabled
    assert "Puntaje de riesgo" not in _html(at)


def test_manual_analizar():
    at = _app()
    for clave in CIFRAS_ENTRADA:
        at.number_input(key=f"in_{clave}").set_value(100.0)
    at.run()
    assert not at.button(key="analizar").disabled
    at.button(key="analizar").click().run()
    assert not at.exception and "Puntaje de riesgo" in _html(at)


def test_pasos_datos_y_resultado():
    """1 Datos muestra la carga de cifras; 2 Resultado, el análisis; las cifras se conservan al alternar."""
    at = _app()
    at.button(key="ej_2").click().run()
    at.button(key="analizar").click().run()
    assert "Puntaje de riesgo" in _html(at) and "Carga los datos de la empresa" not in _html(at)
    at.button(key="paso_off_datos").click().run()
    assert "Carga los datos de la empresa" in _html(at) and "Puntaje de riesgo" not in _html(at)
    assert at.number_input(key="in_activo_total").value is not None
    at.button(key="paso_off_resultado").click().run()
    assert not at.exception and "Puntaje de riesgo" in _html(at)
    at.button(key="cambiar_datos").click().run()
    assert "Carga los datos de la empresa" in _html(at)


def test_inicio_por_defecto_y_navegacion():
    at = AppTest.from_file(RUTA_APP, default_timeout=60)
    at.run()
    assert not at.exception
    html = _html(at)
    assert "Inteligencia Artificial" in html and "Transparencia" in html
    assert "y lo que no" not in html and "Resultado del análisis" not in html
    assert "Ilustración" not in html and "kx-mini-anillo" not in html  # sin gráfica ilustrativa
    # barra superior: solo Inicio, Analizar y Modelo (sin Proyecto ni botón redundante)
    etiquetas = [b.label for b in at.button if b.key and b.key.startswith("nav_")]
    assert etiquetas == ["Inicio", "Analizar", "Modelo"]
    assert "kx-pie-franja" in html
    at.button(key="inicio_analizar").click().run()
    assert not at.exception and "Carga los datos de la empresa" in _html(at)


def test_pagina_modelo():
    at = _app("Modelo")
    assert "Matriz de confusión" in _html(at) and "0.205" in _html(at)
    html = _html(at)
    assert "Funcionamiento" in html and "Meta de desempeño" in html
    # sin referencias a la documentación interna (códigos de requisitos, tabla del informe)
    assert "RNF" not in html and "Tabla 14" not in html and "Qué tan bien funciona" not in html
    assert [t.label for t in at.tabs] == ["Rendimiento", "Variables", "Proceso"]


def test_pagina_proyecto_retirada():
    at = _app("Proyecto")  # un estado antiguo vuelve a Inicio
    assert "Documentación del proyecto" not in _html(at) and "Inteligencia Artificial" in _html(at)


def test_datos_sin_indicadores_ni_glosario_y_resultado_con_indicadores():
    at = _app()
    at.button(key="ej_1").click().run()
    datos = _html(at)
    assert "Indicadores calculados" not in datos and "Glosario" not in datos  # retirados de Datos
    assert "Datos preliminares" in datos  # el ejemplo muestra sus cifras
    assert at.button(key="analizar").label == "Analizar empresa →"
    at.button(key="analizar").click().run()
    resultado = _html(at)
    assert "Indicadores calculados" in resultado and "Un indicador sin dato (—)" in resultado
    assert "Ver métricas del modelo" not in [b.label for b in at.button]  # botón retirado de Resultado
    assert "Ver métricas del modelo →" not in [b.label for b in _app("Inicio").button]  # y de Inicio


def test_archivo_muestra_datos_preliminares():
    at = _app()
    at.session_state["origen"] = "Archivo (plantilla_empresa.csv)"
    for clave in CIFRAS_ENTRADA:
        at.session_state[f"in_{clave}"] = 100.0
    at.run()
    assert not at.exception and "Datos preliminares" in _html(at)


def test_manual_sin_vista_previa():
    at = _app()
    for clave in CIFRAS_ENTRADA:
        at.number_input(key=f"in_{clave}").set_value(100.0)
    at.run()
    assert "Datos preliminares" not in _html(at)


def test_variables_con_descripcion_flotante_y_sin_ficha():
    from kairox.indicadores import INDICADORES, VARIABLES_MODELO
    at = _app("Modelo")
    html = _html(at)
    assert html.count('class="kx-tip"') == len(VARIABLES_MODELO)
    for v in VARIABLES_MODELO:  # cada globo reutiliza la descripción del glosario
        assert INDICADORES[v][2] in html
    assert "Ficha del modelo guardado" not in html


def test_ejemplo_elegido_se_pinta_y_solo_uno():
    at = _app()
    assert all(at.button(key=f"ej_{n}").proto.type == "secondary" for n in (1, 2, 3))
    at.button(key="ej_2").click().run()
    assert [at.button(key=f"ej_{n}").proto.type for n in (1, 2, 3)] == ["secondary", "primary", "secondary"]
    at.button(key="ej_3").click().run()
    assert [at.button(key=f"ej_{n}").proto.type for n in (1, 2, 3)] == ["secondary", "secondary", "primary"]


def test_al_salir_de_analizar_se_vuelve_a_datos_por_defecto():
    at = _app()
    at.button(key="ej_1").click().run()
    assert "Datos preliminares" in _html(at)
    at.button(key="nav_off_Inicio").click().run()
    at.button(key="nav_off_Analizar").click().run()
    assert not at.exception
    assert "Datos preliminares" not in _html(at)
    assert all(at.button(key=f"ej_{n}").proto.type == "secondary" for n in (1, 2, 3))
    assert at.number_input(key="in_activo_total").value is None
    assert at.button(key="analizar").disabled
    # también desde un resultado ya analizado y saliendo a Modelo
    at.button(key="ej_2").click().run()
    at.button(key="analizar").click().run()
    assert "Puntaje de riesgo" in _html(at)
    at.button(key="nav_off_Modelo").click().run()
    at.button(key="nav_off_Analizar").click().run()
    assert "Puntaje de riesgo" not in _html(at) and "Datos preliminares" not in _html(at)
    assert at.button(key="paso_off_resultado").disabled


def test_resultado_en_dos_columnas_y_orden_de_bloques():
    """Orden de lectura (y del apilado en celular): puntaje, explicación, variables, cómo leer, indicadores."""
    at = _app()
    at.button(key="ej_2").click().run()
    at.button(key="analizar").click().run()
    assert not at.exception
    html = _html(at)
    marcas = ["Puntaje de riesgo", "Explicación individual", "Variables que más usa el modelo",
              "Cómo leer este resultado", "Indicadores calculados"]
    inicio = html.index('<div class="kx-card"><div class="kx-res">')  # el CSS también nombra algunos bloques
    posiciones = [html.index(m, inicio) for m in marcas]
    assert posiciones == sorted(posiciones)
    # la tarjeta de «Cómo leer» ya no va dentro de una columna: sus viñetas se reparten con CSS
    assert html.count("<li>") >= 5 and "kx-leer" in html
    assert "kx-res" in html and "Tiempo de cálculo de la última predicción" in html


def test_boton_analizar_con_y_sin_avisos():
    at = _app()
    assert 'class="kx-aviso"' not in _html(at) and at.button(key="analizar").disabled
    at.number_input(key="in_inventario").set_value(5.0).run()
    html = _html(at)
    assert 'class="kx-bloqueo"' in html and 'class="kx-aviso"' in html and at.button(key="analizar").disabled
