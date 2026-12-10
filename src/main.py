def saudacao(nome):
    return f"Ambiente Python configurado para {nome}."


def main() -> None:
    nome_aluno = input("Digite seu nome: ")
    print(saudacao(nome_aluno))


if __name__ == "__main__":
    main()
