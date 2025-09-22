def processar_lista(numeros):
    for num in numeros:
        if num < 0:
            continue
        if num == 0:
            break
        if num % 2 == 0:
            return num * 2
    return None

lista_teste = [1, 3, -5, 8, 9, 0, 4]
resultado = processar_lista(lista_teste)
print(f"A lista de teste foi: {lista_teste}")
print(f"O resultado do processamento foi: {resultado}")