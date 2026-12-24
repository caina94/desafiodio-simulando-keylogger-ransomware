from cryptography.fernet import Fernet
import os


def carregar_chave():
    with open("chave.key", "rb") as chave_file:
        return chave_file.read()


def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
    dados_descriptografados = f.decrypt(dados)
    with open(arquivo, "wb") as file:
        file.write(dados_descriptografados)


def encontrar_arquivos(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome not in ("ransomware_teste.py", "LEIA ISSO.TXT") and not nome.endswith(".key"):
                lista.append(caminho)
    return lista


def main():
    chave = carregar_chave()
    alvo = "arquivo_de_teste.txt"

    if os.path.exists(alvo):
        descriptografar_arquivo(alvo, chave)
        print("Arquivo restaurado com sucesso!")
    else:
        print(f"Arquivo '{alvo}' não encontrado em: {os.getcwd()}")


if __name__ == "__main__":
    main()