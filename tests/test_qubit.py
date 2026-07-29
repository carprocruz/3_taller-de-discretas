import cmath

from qubit_sim import ESTADO_0, X, Z, H, aplicar_compuerta, probabilidades, simular_mediciones


def test_x_invierte_el_estado():
    estado = aplicar_compuerta(X, ESTADO_0)
    p0, p1 = probabilidades(estado)
    assert cmath.isclose(p0, 0.0, abs_tol=1e-9)
    assert cmath.isclose(p1, 1.0, abs_tol=1e-9)


def test_h_da_probabilidades_cercanas_a_mitad_y_mitad():
    estado = aplicar_compuerta(H, ESTADO_0)
    p0, p1 = probabilidades(estado)
    assert cmath.isclose(p0, 0.5, abs_tol=1e-9)
    assert cmath.isclose(p1, 0.5, abs_tol=1e-9)


def test_hh_regresa_al_estado_original():
    estado = aplicar_compuerta(H, aplicar_compuerta(H, ESTADO_0))
    p0, p1 = probabilidades(estado)
    assert cmath.isclose(p0, 1.0, abs_tol=1e-9)
    assert cmath.isclose(p1, 0.0, abs_tol=1e-9)


def test_mediciones_simuladas_se_acercan_a_la_probabilidad_teorica():
    estado = aplicar_compuerta(H, ESTADO_0)
    frecuencias = simular_mediciones(estado, num_mediciones=2000)
    # con 2000 tiradas, deberia quedar razonablemente cerca de 0.5
    assert abs(frecuencias["0"] - 0.5) < 0.1
    assert abs(frecuencias["1"] - 0.5) < 0.1
