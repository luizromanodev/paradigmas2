import math

while True:
    print("1. Calcular o quadrado de um numero")
    print("2. Calcular o fatorial de um numero")
    print("3. Sair do programa")
    
    opcao_str = input("Escolha uma opcao: ")
    
    if not opcao_str.isdigit():
        print("Opcao invalida")
        continue
    
    opcao = int(opcao_str)

    if opcao == 1:
        try:
            numero = int(input("Digite um numero: "))
            print(f"O quadrado de {numero} e: {numero ** 2}")
        except ValueError:
            print("Entrada invalida.")
    elif opcao == 2:
        try:
            numero = int(input("Digite um numero: "))
            if numero < 0:
                print("Fatorial nao definido para negativos.")
            else:
                print(f"O fatorial de {numero} e: {math.factorial(numero)}")
        except ValueError:
            print("Invalido.")
    elif opcao == 3:
        print("Saindo...")
        break
    else:
        print("Opcao invalida")