def tabuada(num: int) -> list[tuple[int, int]]:
    return [(i, num * i) for i in range(1, 11)]


def main() -> None:
    num = int(input('Digite um numero para ver a sua tabuada: '))
    print('-----------------------------')
    for i, resultado in tabuada(num):
        print(num, 'X', i, '=', resultado)
    print('-----------------------------')


if __name__ == '__main__':
    main()
