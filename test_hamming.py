import pytest
from hamming import codificar, decodificar, sindrome, CanalHalfDuplex, ber, experimento

@pytest.mark.parametrize('numero',range(16))
@pytest.mark.parametrize('posicion',range(1,8))
def test_error_individual(numero,posicion):
    datos=format(numero,'04b')
    original=codificar(datos)
    assert sindrome(original)==0
    recibido,p=CanalHalfDuplex().transmitir(original,'A->B',posicion=posicion)
    recuperado,corregido,s=decodificar(recibido)
    assert p==s==posicion
    assert recuperado==datos and corregido==original
    assert ber(original,recibido)==1/7
    assert ber(original,corregido)==0

@pytest.mark.parametrize('numero',range(16))
def test_sin_error(numero):
    datos=format(numero,'04b')
    assert decodificar(codificar(datos))[0]==datos
    assert decodificar(codificar(datos))[2]==0

def test_entrada_invalida():
    with pytest.raises(ValueError): codificar('1021')

def test_canal():
    canal=CanalHalfDuplex()
    canal.ocupado=True
    with pytest.raises(RuntimeError): canal.transmitir([0]*7,'B->A')
    canal.ocupado=False
    assert canal.transmitir([0]*7,'B->A',error=False)==([0]*7,0)

def test_ber():
    assert experimento(1000)==(1000,0,7000)
