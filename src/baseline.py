import json

from src.hash_engine import calculate_sha256

def generate_baseline(file_paths):
    baseline = {}

    for arquivo in file_paths:
        file_hash = calculate_sha256(arquivo)

        baseline[arquivo] = file_hash

    return baseline

def save_baseline(baseline, output_path):
    with open(output_path, "w") as file:
        json.dump(baseline, file, indent=4)


def load_baseline(input_path):
    with open(input_path, "r") as file:
        baseline = json.load(file)

    return baseline

if __name__ == "__main__":
    arquivos = [
        "tests/teste.txt",
        "tests/segundo_teste.txt"
        ]

    baseline = generate_baseline(arquivos)

    save_baseline(baseline, "data/baseline.json")

    baseline_carregada = load_baseline("data/baseline.json")

    print(baseline_carregada)