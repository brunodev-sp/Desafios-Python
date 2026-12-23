import importlib.util
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def carregar(nome_arquivo):
    caminho = RAIZ / nome_arquivo
    spec = importlib.util.spec_from_file_location(caminho.stem, caminho)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


desafio06 = carregar('Desafio 06.py')
desafio09 = carregar('Desafio 09.py')
desafio22 = carregar('Desafio 22.py')


def test_dobro_triplo_raiz():
    assert desafio06.dobro_triplo_raiz(9) == (18, 27, 3.0)


def test_tabuada_de_1_a_10():
    assert desafio09.tabuada(5) == [(i, 5 * i) for i in range(1, 11)]


def test_analisar_nome_completo():
    dados = desafio22.analisar_nome('  Bruno Silva  ')
    assert dados['maiusculo'] == 'BRUNO SILVA'
    assert dados['total_letras'] == 10
    assert dados['primeiro_nome'] == 'Bruno'
    assert dados['letras_primeiro_nome'] == 5


def test_analisar_nome_unico():
    dados = desafio22.analisar_nome('Bruno')
    assert dados['primeiro_nome'] == 'Bruno'
    assert dados['total_letras'] == 5
