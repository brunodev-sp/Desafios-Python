def dobro_triplo_raiz(num: float) -> tuple[float, float, float]:
    return num * 2, num * 3, num ** 0.5


def main() -> None:
    num = int(input('Digite um numero: '))
    dobro, triplo, raiz = dobro_triplo_raiz(num)
    print(f'O dobro de {num} é: {dobro}')
    print(f'O triplo de {num} é: {triplo}')
    print(f'A raiz quadrada de {num} é: {raiz}')


if __name__ == '__main__':
    main()
