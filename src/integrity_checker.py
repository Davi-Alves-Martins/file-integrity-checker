from src.hash_engine import calculate_sha256
from src.baseline import load_baseline

def verify_integrity(baseline):
    for caminho, hash_original in baseline.items():
        hash_atual = calculate_sha256(caminho)
        if hash_atual == hash_original:
            print(f"O arquivo {caminho} está INTEGRO")
        else:
            print(f"O arquivo {caminho} foi ALTERADO!")

if __name__ == "__main__":
    baseline = load_baseline("data/baseline.json")
    verify_integrity(baseline)