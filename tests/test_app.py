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
    assert "El activo total debe ser mayor que cero" in html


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
    html = _html(at)
    assert f"{fila['puntaje_referencia']:.2f}" in html and etiqueta in html
    assert f"Lo que ocurrió: {ocurrio}" in html and ejemplos.rotulo(fila["tipo"]) in html
    assert "Umbral 0.50" in html and "Variables que más usa el modelo" in html
    assert "Tiempo de cálculo de la última predicción" in html
    # el puntaje no se presenta como probabilidad ni como porcentaje
    assert "robabilidad real" in html and "% de probabilidad" not in html
    assert f"{fila['puntaje_referencia'] * 100:.0f} %" not in html


def test_campos_manuales_parten_del_ejemplo_y_editar_oculta_rotulo():
    at = _app()
    at.button(key="ej_1").click().run()
    assert "Lo que ocurrió" in _html(at)
    at.button(key="paso_off_datos").click().run()
    assert at.number_input(key="in_activo_total").value == pytest.approx(18047.101)
    at.number_input(key="in_activo_total").set_value(18000.0).run()
    assert not at.exception and "modificadas" in _html(at)
    at.button(key="paso_off_resultado").click().run()
    html = _html(at)
    assert "Lo que ocurrió: la empresa" not in html and "modificadas" in html
    assert "Puntaje de riesgo" in html  # el resultado se recalcula


def test_bloqueo_desactiva_el_boton():
    at = _app()
    at.button(key="ej_1").click().run()
    at.button(key="paso_off_datos").click().run()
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
