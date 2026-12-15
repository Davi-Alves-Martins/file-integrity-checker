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

## Sessão 04 — Integrity Verification

### Data: 13/12/2026

## Objetivo

Implementar um mecanismo capaz de verificar a integridade dos arquivos monitorados, comparando seus hashes SHA-256 atuais com os hashes originais armazenados na baseline.

### Conceitos estudados

- Comparação de hashes SHA-256.

- Operador de comparação ==.

- Diferença entre atribuição (=) e comparação (==).

- Estruturas condicionais if e else.

- Iteração sobre dicionários utilizando .items().

- Reutilização de funções e separação de responsabilidades.

- Integração entre módulos Python.

## Implementação

Foi criado o arquivo src/integrity_checker.py, responsável por verificar se os arquivos monitorados sofreram alterações.

### Função implementada:

- verify_integrity(baseline): percorre os arquivos da baseline, calcula seus hashes atuais e compara os resultados com os hashes originais.

- A função utiliza calculate_sha256() do módulo hash_engine.py, evitando duplicação de código.

- Também foi realizada a integração com load_baseline(), do módulo baseline.py, para carregar os hashes armazenados em JSON.

## Arquitetura atual

hash_engine.py: responsável pelo cálculo dos hashes SHA-256.

baseline.py: responsável pela geração, salvamento e carregamento da baseline.

integrity_checker.py: responsável pela comparação dos hashes e identificação de alterações.

## Testes realizados

- Arquivos sem alterações: identificados como UNCHANGED.

- Arquivo com conteúdo modificado: identificado como MODIFIED.

- Arquivo restaurado ao conteúdo original: voltou a ser identificado como UNCHANGED.

Todos os três cenários foram executados com sucesso.

## Aprendizados importantes

- O mesmo conteúdo sempre produz o mesmo hash SHA-256.

- A alteração no conteúdo de um arquivo modifica seu hash.

- A baseline funciona como referência para verificar a integridade.

- O integrity_checker não calcula o hash por conta própria: reutiliza o Hash Engine.

- A separação de responsabilidades torna o projeto mais organizado e fácil de manter.

## Limitações identificadas

Atualmente, a verificação ainda não trata arquivos excluídos. Caso um arquivo presente na baseline não seja encontrado, poderá ocorrer um FileNotFoundError.

Essa situação será trabalhada na próxima etapa, junto com a identificação de arquivos adicionados e removidos.

## Próxima etapa

### Etapa 05 — File Monitoring

Expandir o mecanismo para identificar:

- Arquivos modificados.

- Arquivos adicionados.

- Arquivos removidos.

## Sessão 05 — File Monitoring: Descoberta de Arquivos

**Data:** 15/12/2026

### Objetivo
Iniciar o desenvolvimento do módulo `file_monitor.py`, responsável por identificar os arquivos existentes no diretório monitorado e preparar o projeto para detectar arquivos adicionados, removidos e modificados.

### Conceitos estudados

- `pathlib`: biblioteca para trabalhar com caminhos de arquivos e diretórios.
- `Path`: representa um caminho no sistema de arquivos.
- `iterdir()`: percorre os elementos diretamente dentro de um diretório.
- `rglob("*")`: realiza uma busca recursiva, incluindo os subdiretórios.
- `is_file()`: verifica se um caminho representa um arquivo.
- `append()`: adiciona elementos ao final de uma lista.
- Busca recursiva: permite localizar arquivos em diferentes níveis de uma estrutura de diretórios.

### Implementação

Foi desenvolvida a função `discover_files(directory)`, responsável por localizar arquivos no diretório informado e em seus subdiretórios.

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

### Testes realizados

- Busca de arquivos no diretório principal.
- Busca de arquivos em subdiretórios.
- Verificação de que a busca recursiva encontra arquivos em diferentes níveis.
- Confirmação de que somente arquivos são adicionados à lista retornada.

**Resultado:** testes realizados com sucesso.

### Aprendizados

A principal diferença entre `iterdir()` e `rglob("*")` é o alcance da busca. Enquanto `iterdir()` percorre somente os elementos diretamente dentro de um diretório, `rglob("*")` também percorre seus subdiretórios.

Também foi compreendido como utilizar `is_file()` para filtrar os resultados e `append()` para armazenar os caminhos encontrados em uma lista.

### Próxima etapa

Continuar o desenvolvimento do `file_monitor.py`:

1. Padronizar os caminhos retornados por `discover_files()`.
2. Comparar os caminhos atuais com os caminhos registrados no baseline.
3. Identificar arquivos adicionados (`ADDED`) e removidos (`DELETED`).
4. Integrar a comparação de hashes para identificar arquivos modificados (`MODIFIED`) e inalterados (`UNCHANGED`).