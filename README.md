# Conversor de Moedas (Terminal)

Este projeto é um **conversor de moedas em Python**, utilizando a API gratuita [exchangerate.host](https://exchangerate.host). 
O programa é executado no terminal e permite converter valores entre diversas moedas internacionais.

## Funcionalidades

- Consulta de moedas suportadas (`lista`)
- Conversão de qualquer valor entre duas moedas
- Mostra a taxa de conversão
- Comandos para sair (`sair`, `quit`, `q`)

## Estrutura do projeto

```
conversor_moedas/
│
├── venv/                   # Ambiente virtual (não versionado)
├── conversor/              # Pacote com módulos
│   ├── __init__.py
│   ├── api.py              # Funções de acesso à API
│   └── ui.py               # Interface do terminal
├── main.py                 # Script principal
├── requirements.txt
├── .gitignore
└── README.md
```

## Instalação

1. Clone o projeto:

```bash
git clone <url-do-repositorio>
cd conversor_moedas
```

2. Crie e ative o ambiente virtual:

```bash
python3 -m venv venv
source venv/bin/activate   # Linux/Mac
# ou
venv\Scripts\activate    # Windows
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

## Como usar

Execute o programa:

```bash
python main.py
```

- Digite a **quantidade** que deseja converter.
- Digite o **código da moeda de origem** (ex: USD).
- Digite o **código da moeda de destino** (ex: BRL).
- Use `lista` para ver alguns códigos de moedas disponíveis.
- Use `sair` ou `q` para encerrar o programa.

## Exemplo de uso

```
Quantidade (ou 'sair' para encerrar, 'lista' para ver códigos): 10
De (código, ex: USD): USD
Para (código, ex: BRL): BRL

10.00 USD = 52.34 BRL  (taxa: 1 USD = 5.234000 BRL)
```

## Licença

Projeto gratuito para fins de estudo e prática.
