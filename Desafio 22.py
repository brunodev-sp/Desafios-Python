def analisar_nome(nome: str) -> dict:
    nome = nome.strip()
    partes = nome.split()
    return {
        'maiusculo': nome.upper(),
        'minusculo': nome.lower(),
        'total_letras': len(nome.replace(' ', '')),
        'primeiro_nome': partes[0] if partes else '',
        'letras_primeiro_nome': len(partes[0]) if partes else 0,
    }


def main() -> None:
    nome = input('Digite seu nome completo: ').strip()
    dados = analisar_nome(nome)
    print(f"Seu nome em maiúsculo é: {dados['maiusculo']}")
    print(f"Seu nome em minúsculas é: {dados['minusculo']}")
    print(f"Seu nome tem ao todo {dados['total_letras']} letras")
    print(f"Seu primeiro nome é {dados['primeiro_nome']} e ele tem {dados['letras_primeiro_nome']} letras")


if __name__ == '__main__':
    main()
