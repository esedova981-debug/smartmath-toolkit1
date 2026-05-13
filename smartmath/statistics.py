def orta_qiy(numbers):
    return sum(numbers) / len(numbers)

def median(numbers):
    numbers = sorted(numbers)
    n = len(numbers)
    if n % 2 == 0:
        return (numbers[n // 2 - 1] + numbers[n // 2]) / 2
    else:
        return numbers[n //2]


def mod(numbers):
    if not numbers:
        return None
    counts = {}
    for num in numbers:
        counts[num] = counts.get(num, 0) + 1
    max_count = max(counts.values())
    modlar = [k for k, v in counts.items() if v == max_count]
    
    return modlar if len(modlar) > 1 else modlar[0]

def variasiya_amplitudasi(numbers):
    if not numbers:
        return 0
    return max(numbers) - min(numbers)

def dispersiya(numbers):
    if not numbers:
        return 0
    orta = orta_qiy(numbers)
    cemi = sum((x - orta) ** 2 for x in numbers)
    return cemi / len(numbers)

def standart_meyl(numbers):
    return dispersiya(numbers) ** 0.5

def həndəsi_orta(numbers):
    if not numbers:
        return 0
    hasil = 1
    for n in numbers:
        hasil *= n
    return hasil ** (1 / len(numbers))