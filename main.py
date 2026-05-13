from smartmath.algebra import (xetti_funk, kvadratik_ten, kok_hesab, faiz, quvvet, cem, cixma, vurma, bolme, faktoriyal, loqarifma,ededi_silsile_heddi, ededi_silsile_cemi)
from smartmath.statistics import orta_qiy, median,mod, variasiya_amplitudasi, dispersiya, standart_meyl, həndəsi_orta
from smartmath.plotter import qrafik

while True:
    print("--- SmartMath Seçimlər ---")
    n = input("Əməl: (xetti_funksiya, kvadratik_ten, kok_hesab, faiz, quvvet, calc(cem, cixma, vurma, bolme), orta_qiy, mod, variasiya, dispersiya, standart_meyl, hendesi_orta,faktoriyal, loqarifma, silsile, bitir): ")

    if n == "xetti_funksiya":
        a = int(input("y=a*x+b də a-nı daxil et: "))
        b = int(input("y=a*x+b də b-ni daxil et: "))
        print("Nəticə:", xetti_funk(a, b))
        qrafik(a, b)

    elif n == "kvadratik_ten":
        a = int(input("y=ax^2+bx+c də a-nı daxil et: "))
        b = int(input("y=ax^2+bx+c də b-ni daxil et: "))
        c = int(input("y=ax^2+bx+c də c-ni daxil et: "))
        print("Köklər:", kvadratik_ten(a, b, c))

    elif n == "kok_hesab":
        a = int(input("Kökü tapılacaq ədəd: "))
        print("Nəticə:", kok_hesab(a))

    elif n == "faiz":
        a = int(input("Ədəd: "))
        b = int(input("Faizi (məs: 20): "))
        print("Nəticə:", faiz(a, b))

    elif n == "quvvet":
        a = int(input("Əsas: "))
        b = int(input("Qüvvət: "))
        print("Nəticə:", quvvet(a, b))

    elif n == "calc":
        a = int(input("Birinci ədəd: "))
        b = int(input("İkinci ədəd: "))
        t = input("Hansı əməl? (cem, cixma, vurma, bolme): ")
        if t == "cem": print(cem(a, b))
        elif t == "cixma": print(cixma(a, b))
        elif t == "vurma": print(vurma(a, b))
        elif t == "bolme": print(bolme(a, b))

    elif n == "orta_qiy":
        ededler = []
        t = int(input("Neçə ədəd daxil edəcəksən? "))
        for i in range(t):
            a = int(input(f"{i+1}-ci ədəd: "))
            ededler.append(a)
        print("Orta qiymət:", orta_qiy(ededler))
        v = input("Median tapılsın? (beli/xeyr): ")
        if v == "beli":
            print("Median:", median(ededler))

    elif n == "mod":
        t = int(input("Neçə ədəd daxil edəcəksən? "))
        ededler = [float(input(f"{i+1}-ci ədəd: ")) for i in range(t)]
        print("Mod:", mod(ededler))

    elif n == "variasiya":
        t = int(input("Neçə ədəd daxil edəcəksən? "))
        ededler = [float(input(f"{i+1}-ci ədəd: ")) for i in range(t)]
        print("Variasiya amplitudası (Range):", variasiya_amplitudasi(ededler))

    elif n == "dispersiya":
        t = int(input("Neçə ədəd daxil edəcəksən? "))
        ededler = [float(input(f"{i+1}-ci ədəd: ")) for i in range(t)]
        print("Dispersiya:", dispersiya(ededler))

    elif n == "standart_meyl":
        t = int(input("Neçə ədəd daxil edəcəksən? "))
        ededler = [float(input(f"{i+1}-ci ədəd: ")) for i in range(t)]
        print("Standart meyl:", standart_meyl(ededler))

    elif n == "hendesi_orta":
        t = int(input("Neçə ədəd daxil edəcəksən? "))
        ededler = [float(input(f"{i+1}-ci ədəd: ")) for i in range(t)]
        print("Həndəsi orta:", həndəsi_orta(ededler))

    elif n == "faktoriyal":
        a = int(input("Ədəd: "))
        print("Nəticə:", faktoriyal(a))

    elif n == "loqarifma":
        x = float(input("Ədəd (x): "))
        b = float(input("Əsas (məs: 10): "))
        print("Nəticə:", loqarifma(x, b))

    elif n == "silsile":
        a1 = int(input("Birinci hədd (a1): "))
        d = int(input("Silsilə fərqi (d): "))
        h = int(input("Həddin nömrəsi (n): "))
        an = ededi_silsile_heddi(a1, d, h)
        print(f"{h}-ci hədd: {an}")
        v = input("Cəm tapılsın? (beli/xeyr): ")
        if v == "beli":
            print("Cəm:", ededi_silsile_cemi(a1, an, h))

    elif n == "bitir":
        break
    
    else:
        print("Əməl düzgün deyil, yenidən daxil et")