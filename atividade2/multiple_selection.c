#include <stdio.h>

long long calcularFatorial(int n) {
    if (n < 0) return -1;
    long long resultado = 1;
    for (int i = 1; i <= n; i++) {
        resultado *= i;
    }
    return resultado;
}

int main() {
    int opcao;
    int numero;

    do {
        printf("1. Calcular o quadrado de um numero\n");
        printf("2. Calcular o fatorial de um numero\n");
        printf("3. Sair do programa\n");
        printf("Escolha uma opcao: ");
        scanf("%d", &opcao);

        switch (opcao) {
            case 1:
                printf("Digite um numero: ");
                scanf("%d", &numero);
                printf("O quadrado de %d e: %d\n", numero, numero * numero);
                break;
            case 2:
                printf("Digite um numero: ");
                scanf("%d", &numero);
                if (numero < 0) {
                    printf("Fatorial nao definido para negativos.\n");
                } else {
                    printf("O fatorial de %d e: %lld\n", numero, calcularFatorial(numero));
                }
                break;
            case 3:
                printf("Saindo...\n");
                break;
            default:
                printf("Opcao invalida!\n");
        }
    } while (opcao != 3);

    return 0;
}