import math
def xetti_funk(a, b):
    if a == 0:
        raise ValueError("a sıfır ola bilməz")
    return -b / a

def kvadratik_ten(a, b, c):
    d = b ** 2 - 4 * a * c
    if d < 0:
        return None
    x1 = (-b + d ** 0.5) / (2 * a)
    x2 = (-b - d ** 0.5) / (2 * a)
    return x1, x2

def faiz(a, b):
    return (a / b) * 100

def kok_hesab(x):
    if x < 0:
        raise ValueError("menfi ededin koku yoxdur")
    return x ** 0.5

def quvvet(x, y):
    return x ** y

def cem(a, b):
    return a + b

def cixma(a, b):
    return a - b

def vurma(a, b):
    return a * b

def bolme(a, b):
    if b == 0:
        raise ValueError("0-a bölmək olmaz")
    return a / b

def faktoriyal(n):
    if n < 0:
        raise ValueError("Mənfi ədədin faktoriyalı yoxdur.")
    if n == 0 or n == 1:
        return 1
    netice = 1
    for i in range(2, n + 1):
        netice *= i
    return netice

def loqarifma(x, esas=math.e):
    if x <= 0 or esas <= 0 or esas == 1:
        raise ValueError("Loqarifmanın təyin oblastı pozulub.")
    return math.log(x, esas)

def ededi_silsile_heddi(a1, d, n):
    return a1 + (n - 1) * d

def ededi_silsile_cemi(a1, an, n):
    return (n * (a1 + an)) / 2

def hendesi_silsile_heddi(b1, q, n):
    return b1 * (q ** (n - 1))

def modul(x):
    return abs(x)

def orta_qiymet(*ededler):
    if not ededler:
        return 0
    return sum(ededler) / len(ededler)

def hipotenuz(a, b):
    return (a**2 + b**2) ** 0.5

def derece_to_radian(derece):
    return derece * (math.pi / 180)

def radian_to_derece(radian):
    return radian * (180 / math.pi)
