import hashlib


def calculate_sha256(file_path):
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(4096)

            if not chunk:
                break

            sha256_hash.update(chunk)
    return sha256_hash.hexdigest()

if __name__ == "__main__":
    file_path = "tests/teste.txt"

    file_hash = calculate_sha256(file_path)

    print(f"SHA-256: {file_hash}")