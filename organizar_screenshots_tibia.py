from pathlib import Path

caminho_pasta_screenshots = (
    Path.home() / "AppData" / "Local" / "Tibia" / "packages" / "Tibia" / "screenshots"
)


def organizar_screenshots():
    contar_prints = 0

    for arquivo in caminho_pasta_screenshots.iterdir():
        if arquivo.is_file() and arquivo.name.endswith(".png"):
            try:
                data, hora, nome, origem_e_formato = arquivo.name.split("_")
                origem, formato = origem_e_formato.split(".")
            except ValueError:
                print(f"Não foi possível fazer o split do arquivo {arquivo.name}. ")
                continue

            pasta_nome = caminho_pasta_screenshots / nome
            if not pasta_nome.exists():
                pasta_nome.mkdir()
                print(f"Pasta {pasta_nome} criada com sucesso. ")

            pasta_origem = pasta_nome / origem
            if not pasta_origem.exists():
                pasta_origem.mkdir()

            novo_nome = f"{nome}_{origem}_{data}_{hora}.{formato}"
            novo_caminho = pasta_origem / novo_nome
            try:
                arquivo.rename(novo_caminho)
                contar_prints += 1
                print(f"Arquivo {arquivo.name} movido e renomeado com sucesso. ")
            except OSError as erro:
                print(f"Erro ao tentar renomear e mover o arquivo: {erro}")

    print(f"\nForam movidas {contar_prints} screenshots. \n")


if __name__ == "__main__":
    print("Iniciando organizador de screenshots...")
    organizar_screenshots()
    print("Todas as screenshots foram movidas com sucesso. Encerrando... ")
    input("Pressione Enter para sair...")
