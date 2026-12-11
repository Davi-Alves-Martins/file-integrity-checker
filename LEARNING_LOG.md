# Learning Log

## Sessão 1 - Hash Engine

### O que aprendi?
- SHA-256
- hashlib
- Leitor de arquivo binário
- Processamento Chunk
- Funções Python

### O que implementei?
- calculate_sha256()

### Desafios
- Entender EOF e break.

### Próxima sessão
- Gerador de Baseline
- Dicionários Python
- JSON serialization

-----
# Learning Log — 11/12/2026

## Sessão 2 — Baseline Generation

**Status:** Implementação funcional e testes realizados.

### 1. Objetivo da sessão

Desenvolver o módulo responsável por gerar, salvar e carregar uma baseline de integridade dos arquivos monitorados pelo File Integrity Checker.

A baseline representa o estado de referência dos arquivos, armazenando seus caminhos e respectivos hashes SHA-256.

### 2. Conceitos estudados

- **Dicionários (`dict`):** estrutura de dados que armazena pares de chave e valor.
- **JSON:** formato utilizado para armazenar e transportar dados.
- **Serialização:** conversão de uma estrutura Python para um formato persistente.
- **Desserialização:** recuperação dos dados JSON para uma estrutura Python.
- **Escopo de variáveis:** variáveis locais podem ter o mesmo nome em funções diferentes sem interferir umas nas outras.
- **Modos de abertura de arquivos:** `r`, `w`, `a` e `x`.
- **Persistência de dados:** armazenamento que permanece disponível mesmo após o encerramento do programa.
- **Separação de responsabilidades:** cada função possui uma responsabilidade específica.

### 3. Implementação realizada

Arquivo: `src/baseline.py`

Foram implementadas três funções:

**`generate_baseline(file_paths)`**
- Recebe uma lista de caminhos.
- Percorre os arquivos utilizando `for`.
- Chama `calculate_sha256()` para calcular o hash de cada arquivo.
- Armazena o caminho como chave e o hash como valor em um dicionário.
- Retorna o dicionário.

**`save_baseline(baseline, output_path)`**
- Recebe o dicionário da baseline e o caminho de saída.
- Abre o arquivo no modo `w`.
- Utiliza `json.dump()` para salvar os dados em JSON.
- Utiliza `indent=4` para facilitar a leitura do arquivo.

**`load_baseline(input_path)`**
- Recebe o caminho do arquivo JSON.
- Abre o arquivo no modo `r`.
- Utiliza `json.load()` para recuperar os dados.
- Retorna o dicionário carregado.

### 4. Testes realizados

- Geração de baseline para um arquivo.
- Geração de baseline para múltiplos arquivos.
- Salvamento dos dados em `data/baseline.json`.
- Leitura da baseline salva.
- Verificação de persistência após encerrar e executar novamente o programa.
- Teste de inclusão de novos caminhos na lista de arquivos.

**Resultado:** todos os testes realizados apresentaram o comportamento esperado.

### 5. Principais aprendizados

- Uma função pode receber uma lista com qualquer quantidade de arquivos, sem precisar ser modificada.
- O dicionário Python organiza os caminhos e seus respectivos hashes.
- O JSON permite persistir os dados para utilização em outras execuções.
- Dois arquivos com conteúdos idênticos possuem o mesmo hash SHA-256, independentemente de seus nomes ou caminhos.
- Caminhos diferentes podem identificar arquivos diferentes mesmo quando possuem o mesmo nome.
- O caminho relativo utilizado para salvar o JSON depende do diretório de trabalho atual.
- O modo `w` cria o arquivo caso ele não exista e sobrescreve seu conteúdo caso já exista.

### 6. Arquitetura atual

| Arquivo | Responsabilidade |
|---|---|
| `src/hash_engine.py` | Cálculo de hashes SHA-256 |
| `src/baseline.py` | Geração, salvamento e carregamento da baseline |
| `data/baseline.json` | Persistência da baseline |

### 7. Pontos de atenção

- O modo `w` sobrescreve o conteúdo existente.
- Arquivos inexistentes podem gerar exceções.
- A baseline precisa ser protegida: se um invasor conseguir modificar tanto o arquivo monitorado quanto a baseline, poderá comprometer a verificação de integridade.
- A proteção da baseline será aprofundada em etapas posteriores.

### 8. Próxima sessão

**Etapa 04 — Integrity Verification**

Objetivos:
- Calcular novamente os hashes dos arquivos.
- Comparar os hashes atuais com os hashes registrados na baseline.
- Identificar arquivos modificados.
- Entender a lógica de comparação e os possíveis resultados.
- Preparar a identificação de arquivos adicionados e removidos.

**Observação:** antes de iniciar a implementação, revisar a arquitetura atual e estudar os fundamentos teóricos da verificação de integridade.