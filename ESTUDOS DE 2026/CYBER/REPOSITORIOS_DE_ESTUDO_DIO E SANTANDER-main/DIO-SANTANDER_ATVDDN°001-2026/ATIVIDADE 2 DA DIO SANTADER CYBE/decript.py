
from cryptography.fernet import Fernet
import os
os.system("clear")

def ccv():
    with open("chave.key", "rb") as chave_file:
        return chave_file.read()

def dsa(arq, cv):
    f = Fernet(cv)
    with open(arq, "rb") as file:
        dados = file.read()
    dados_originais = f.decrypt(dados)
    with open(arq.removesuffix(".enc"), "wb") as file:
        file.write(dados_originais)
    print("Arquivo descriptografado com sucesso!")

def main():
    chave = ccv()
    arquivo = input("Arquivo de teste (.enc): ")

    if not arquivo.endswith(".enc"):
        print("Informe um arquivo .enc")
        return
    if not os.path.isfile(arquivo):
        print("Arquivo não encontrado!")
        return
    dsa(arquivo, chave)


if __name__ == "__main__":
    main()