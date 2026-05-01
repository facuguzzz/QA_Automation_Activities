from ..calculadora import sumar, restar, dividir, multiplicar

import pytest

#fixtures
@pytest.fixture
def numeros_enteros():
    return 20, 5

@pytest.fixture
def numeros_flotantes():
    return 0.4, 3.7


##sumar
@pytest.mark.smoke
@pytest.mark.parametrize(
        "a, b, resultado", [
            (1, 2, 3),
            (4, 5, 9),
            (10,59,69)
        ]
)
def test_sumar_enteros(a, b, resultado):
    assert sumar(a, b) == resultado

@pytest.mark.smoke
def test_sumar_flotantes(numeros_flotantes):
    a, b = numeros_flotantes
    assert sumar(a, b) == pytest.approx(4.1)

##restar
@pytest.mark.parametrize(
        "a, b, resultado", [
            (-2, 2, -4),
            (4, 1, 3),
            (100,50,50)
        ]
)
def test_restar_signos_opuestos(a, b, resultado):
    assert restar(a, b) == resultado


@pytest.mark.parametrize(
        "a, b, resultado", [
            (-0.4,2.5,-2.9),
            (-0.5, 4.9, -5.4),
            (-0.1, 0.2, -0.3)
        ]
)
def test_restar_flotantes_signos_opuesos(a, b, resultado):
    assert restar(a,b) == pytest.approx(resultado)


#dividir
@pytest.mark.exception
def test_dividir_por_cero():
    with pytest.raises(ValueError):
        dividir(1,0)

def test_dividir_enteros(numeros_enteros):
    a, b = numeros_enteros
    assert dividir(a,b) == 4


#multiplicar
def test_multiplicar_flotantes(numeros_flotantes):
    a, b = numeros_flotantes
    assert multiplicar(a, b) == pytest.approx(1.48)

def test_multiplicar_signos_opuestos():
    assert multiplicar(-3, 4) == -12

