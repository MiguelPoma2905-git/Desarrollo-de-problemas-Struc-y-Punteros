def es_primo(n):
    if n < 2: return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0: return False
    return True

numeros = [10, 11, 12, 13, 14, 15]
primos = [n for n in numeros if es_primo(n)]
compuestos = [n for n in numeros if not es_primo(n)]

print("Primos:", primos)
print("Compuestos:", compuestos)
