
from cryptography.fernet import Fernet
from pathlib import Path

PASTA = Path(__file__).resolve().parent
CHAVE = PASTA.parent / "chave.key"

def carregar_chave():
    with open(CHAVE, "rb") as arquivo:
        return arquivo.read()

def descriptografar_arquivo(caminho, chave):
    f = Fernet(chave)

    with open(caminho, "rb") as arquivo:
        dados = arquivo.read()

    dados_recuperados = f.decrypt(dados)

    destino = caminho.with_suffix(".recuperado")

    with open(destino, "xb") as arquivo:
        arquivo.write(dados_recuperados)

    print(f"Arquivo recuperado: {destino.name}")

def main():
    chave = carregar_chave()

    arquivos = [
        PASTA / "senhas.txt.enc",
        PASTA / "dados confidenciais.txt.enc"
    ]

    for arquivo in arquivos:
        if arquivo.exists():
            descriptografar_arquivo(arquivo, chave)
        else:
            print(f"Arquivo não encontrado: {arquivo.name}")

if __name__ == "__main__":
    main()
