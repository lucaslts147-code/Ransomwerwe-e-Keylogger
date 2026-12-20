"""Exemplo de entrada voluntária no terminal; não é um keylogger de sistema."""

def main():
    print("DEMONSTRACAO DE ENTRADA VOLUNTARIA")
    print("Digite apenas uma frase ficticia. Nao informe senhas ou dados pessoais.")
    texto = input("Sua frase: ")
    print("\nTexto recebido nesta sessao:", texto)
    print("Nenhum arquivo foi criado e nenhum dado foi enviado.")

if __name__ == "__main__":
    main()
