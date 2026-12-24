import pathlib

def discover_files(directory):
    directory = pathlib.Path(directory)
    caminho = []
    for file in directory.rglob("*"):
        if file.is_file():
            print("É um arquivo!")
            caminho.append(str(file))
        else:
            print("É um diretório!")
    return caminho

def monitor_files(baseline):
    baseline_paths = baseline.keys()
    current_paths = discover_files("tests")

    original = set(baseline_paths)
    atual = set(current_paths)

    adicionado = atual - original
    removido = original - atual
    comuns = original & atual
    print(f"Adicionado: {adicionado}\nRemovido: {removido}")


if __name__ == "__main__":
    arquivos = discover_files("tests")

    for arquivo in arquivos:
        print("====================")
        print(f"Caminho completo: {arquivo}")
        print(f"Nome: {arquivo}")
        print(f"Diretório pai: {arquivo}")
        print("====================")