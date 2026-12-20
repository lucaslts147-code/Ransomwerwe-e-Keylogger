"""Demonstração didática: criptografia e recuperação somente em memória.
Não acessa arquivos, diretórios, rede ou dados do usuário.
"""
from cryptography.fernet import Fernet

def main():
    original = b"Arquivo ficticio de laboratorio - nenhum arquivo real sera alterado."
    chave = Fernet.generate_key()
    cifra = Fernet(chave)
    criptografado = cifra.encrypt(original)
    recuperado = cifra.decrypt(criptografado)

    print("=== SIMULACAO SEGURA ===")
    print("Texto original:     ", original.decode("utf-8"))
    print("Texto criptografado:", criptografado.decode("ascii"))
    print("Texto recuperado:   ", recuperado.decode("utf-8"))
    print("Recuperacao correta:", recuperado == original)

if __name__ == "__main__":
    main()
