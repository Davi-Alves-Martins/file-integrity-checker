import pathlib

def discover_files(directory):
    directory = pathlib.Path(directory)
    caminho = []
    for file in directory.rglob("*"):
        if file.is_file():
            print("É um arquivo!")
            caminho.append(file)
        else:
            print("É um diretório!")
    return caminho

if __name__ == "__main__":
    arquivos = discover_files("tests")

    for arquivo in arquivos:
        print("====================")
        print(f"Caminho completo: {arquivo}")
        print(f"Nome: {arquivo.name}")
        print(f"Diretório pai: {arquivo.parent}")
        print("====================")