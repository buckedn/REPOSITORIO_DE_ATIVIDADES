
from cryptography.fernet import Fernet
import os
os.system("clear")
def gcc():
    cv = Fernet.generate_key()
    with open("chaves.key", "wb") as chave_file:
        chave_file.write(cv)


def ccv():
    with open("chaves.key", "rb") as chave_file:
        return chave_file.read()

def cpa(arq, cv):
    f = Fernet(cv)
    with open(arq, "rb") as file:
        dados = file.read()
    dado_ccv = f.encrypt(dados)
    with open(arq + ".enc", "wb") as file:
        file.write(dado_ccv)

def dpa(arq, cv):
    f = Fernet(cv)
    with open(arq, "rb") as file:
        dados = file.read()
    dados_originais = f.decrypt(dados)
    with open(arq.removesuffix(".enc"), "wb") as file:
        file.write(dados_originais)

def mae_main():
    if not os.path.exists("chaves.key"):
        gcc()
    chave = ccv()
    print("1 - Criptografar arquivo")
    print("2 - Descriptografar arquivo")
    opcao = input("\nEscolha: ")
    arquivo = input("Caminho do arquivo: ")
    if opcao == "1":
        cpa(arquivo, chave)
        print("Arquivo criptografado!")
    elif opcao == "2":
        dpa(arquivo, chave)
        print("Arquivo descriptografado!")
    else:
        print("Opção inválida!")

if __name__ == "__main__":
    mae_main()
