import pytest
from smartmath.algebra import *
from smartmath.statistics import *

def test_xetti_funk():
    assert xetti_funk(2, 4) == -2

def test_kvadratik_ten():
    assert kvadratik_ten(1, -3, 2) == (2.0, 1.0)

def test_kok():
    assert kok_hesab(16) == 4

def test_faiz():
    assert faiz(50, 200) == 25

def test_quvvet():
    assert quvvet(2, 3) == 8

def test_cem():
    assert cem(2, 3) == 5

def test_cixma():
    assert cixma(5, 3) == 2

def test_vurma():
    assert vurma(3, 4) == 12

def test_bolme():
    assert bolme(10, 2) == 5

def test_orta_qiy():
    assert orta_qiy([1, 2, 3, 4]) == 2.5

def test_median_cut():
    assert median([1, 2, 3, 4]) == 2.5

pytest

