
# Automação de Cadastro de Produtos

## Visão Geral
Automação desenvolvida em Python que realiza o cadastro em massa de produtos em um sistema web. O script abre o navegador, faz login automaticamente na plataforma e cadastra todos os produtos listados em um arquivo CSV, preenchendo os campos do formulário de forma sequencial.

## Funcionalidades
- **Login automático**: Acessa o sistema web via Microsoft Edge e realiza o login com credenciais pré-configuradas
- **Leitura de base de dados**: Importa os produtos a partir do arquivo `produtos.csv` usando Pandas
- **Cadastro em massa**: Percorre todos os produtos da planilha e preenche automaticamente os campos: código, marca, tipo, categoria, preço unitário, custo e observações
- **Tratamento de campos opcionais**: Verifica se o campo de observações está vazio antes de preencher, evitando erros

## Estrutura do Projeto
```
├── automacao.py        # Script principal da automação
├── encontrar_posi.py   # Script auxiliar para capturar posições do mouse (x, y)
├── produtos.csv        # Base de dados com 294 produtos para cadastro
└── readme.md           # Documentação do projeto
```

## Tecnologias Utilizadas
- **Python 3** — Linguagem principal
- **PyAutoGUI** — Automação de mouse e teclado (cliques, digitação, atalhos)
- **Pandas** — Leitura e manipulação do arquivo CSV
- **Time** — Controle de pausas e tempos de espera

## Como Usar
1. Clone o repositório:
   ```bash
   git clone <url-do-repositorio>
   ```
2. Instale as dependências:
   ```bash
   pip install pyautogui pandas
   ```
3. (Opcional) Use o `encontrar_posi.py` para verificar/ajustar as coordenadas de clique na sua tela:
   ```bash
   python encontrar_posi.py
   ```
4. Execute a automação:
   ```bash
   python automacao.py
   ```
> **⚠️ Importante:** Não mova o mouse durante a execução. O script utiliza coordenadas fixas de tela, por isso a resolução do monitor pode afetar o funcionamento.

## Requisitos
- Python 3.x instalado
- Bibliotecas: `pyautogui`, `pandas`
- Microsoft Edge instalado
- Conexão com a internet
- Arquivo `produtos.csv` na mesma pasta do script

## Formato do CSV (`produtos.csv`)
| Coluna          | Descrição                        | Exemplo        |
|-----------------|----------------------------------|----------------|
| codigo          | Código único do produto          | MOLO000251     |
| marca           | Marca do produto                 | Logitech       |
| tipo            | Tipo do produto                  | Mouse          |
| categoria       | Categoria numérica               | 1              |
| preco_unitario  | Preço de venda                   | 25.95          |
| custo           | Custo do produto                 | 6.50           |
| obs             | Observações (opcional)           | Conferir estoque |

## Contribuições
Contribuições são bem-vindas! Abra uma *issue* ou envie um *pull request* com melhorias.
