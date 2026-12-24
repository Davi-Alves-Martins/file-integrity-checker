import pathlib
from src.hash_engine import calculate_sha256
from src.baseline import load_baseline

def discover_files(directory):
    directory = pathlib.Path(directory)
    caminho = []
    for file in directory.rglob("*"):
        if file.is_file():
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
    for arquivo in comuns:
        hash_atual = calculate_sha256(arquivo)
        if hash_atual == baseline[arquivo]:
            print("UNCHANGED")
        else:
            print("MODIFIED")
    print(f"ADDED: {adicionado}\nDELETED: {removido}")


if __name__ == "__main__":
    baseline = load_baseline("data/baseline.json")
    monitor_files(baseline)