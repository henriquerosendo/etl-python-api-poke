🧩 ETL Pokémon — Projeto de Extração, Transformação e Carga de Dados com Python
📖 Sobre o Projeto

Este projeto implementa um pipeline ETL (Extract, Transform, Load) utilizando Python para consumir dados da PokéAPI, tratar as informações e carregá-las em um banco de dados SQL Server.

Após o carregamento, os dados podem ser explorados em ferramentas de BI como Power BI, possibilitando análises sobre os Pokémon (altura, peso, experiência base e tipos).

🚀 Tecnologias Utilizadas
Etapa	Ferramenta / Biblioteca
Extração	requests, time
Transformação	pandas
Carga	pyodbc + SQL Server
Orquestração	Python 3.x
⚙️ Arquitetura do Projeto
etl_pokemon/
│
├── extract.py      # Coleta dados da PokéAPI
├── transform.py    # Padroniza e trata os dados
├── load.py         # Envia os dados para o SQL Server
├── main.py         # Orquestra o processo ETL
└── README.md

🧠 Fluxo ETL

1️⃣ Extração (Extract)
O script extract.py consome a PokéAPI
, coletando informações de cada Pokémon.
Para evitar bloqueios por excesso de requisições, o código aplica um pequeno sleep entre as chamadas.

2️⃣ Transformação (Transform)
O módulo transform.py trata os dados:

Corrige a capitalização dos nomes (Bulbasaur, Ivysaur, etc.);

Converte medidas para metros e quilogramas;

Seleciona e reorganiza colunas relevantes.

3️⃣ Carga (Load)
O módulo load.py utiliza pyodbc para conectar-se ao SQL Server e inserir os registros tratados na tabela Pokemons.

🏦 Estrutura da Tabela no SQL Server

Execute este script antes de rodar o ETL:

CREATE DATABASE AnalyticsPokemonDB;
GO

USE AnalyticsPokemonDB;
GO

CREATE TABLE Pokemons (
    id INT PRIMARY KEY,
    name NVARCHAR(100) NOT NULL,
    types NVARCHAR(100),
    height_m FLOAT,
    weight_kg FLOAT,
    base_experience INT,
    data_carga DATETIME DEFAULT GETDATE()
);
GO

▶️ Como Executar o Projeto
1️⃣ Clonar o repositório
git clone https://github.com/seuusuario/etl-pokemon.git
cd etl-pokemon

2️⃣ Instalar dependências
pip install pandas requests pyodbc

3️⃣ Configurar o banco de dados

No arquivo load.py, altere as informações de conexão:

server = "SEU_SERVIDOR\\SQLEXPRESS"
database = "AnalyticsPokemonDB"

4️⃣ Rodar o ETL
python main.py


Durante a execução, o sistema pedirá a quantidade de Pokémon a extrair:

Digite a quantidade desejada de pokemons que deseja trazer:


Ao final, os dados estarão carregados no SQL Server ✅