
from cryptography.fernet import Fernet
import os

# 1. Gerar uma chave de criptografia e salvar
def gerar_chave():
    chave = Fernet.generate_key()

    with open("chave.key", "wb") as chave_file:
        chave_file.write(chave)

    return chave


# 2. Carregar a chave salva
def carregar_chave():
    with open("chave.key", "rb") as chave_file:
        return chave_file.read()


# 3. Criptografar um arquivo de laboratório
def criptografar_arquivo(arquivo, chave):
    f = Fernet(chave)

    with open(arquivo, "rb") as file:
        dados = file.read()

    dados_criptografados = f.encrypt(dados)

    destino = arquivo + ".enc"

    if os.path.exists(destino):
        print(f"Cópia já existe: {destino}")
        return

    with open(destino, "xb") as file:
        file.write(dados_criptografados)

    print(f"Arquivo criptografado: {destino}")


# 4. Encontrar arquivos na pasta de laboratório
def encontrar_arquivos(diretorio):
    lista = []

    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)

            if (
                nome in ["senhas.txt", "dados confidenciais.txt"]
                and not nome.endswith(".enc")
            ):
                lista.append(caminho)

    return lista


# 5. Execução principal
def main():
    if not os.path.exists("chave.key"):
        gerar_chave()

    chave = carregar_chave()

    arquivos = encontrar_arquivos("test_files")

    for arquivo in arquivos:
        criptografar_arquivo(arquivo, chave)

    print("Processamento do laboratório concluído!")


if __name__ == "__main__":
    main()
