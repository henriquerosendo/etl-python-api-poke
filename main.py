
from extract   import extract_pokemon
from transform import transform_data
from load      import load_to_sqlserver
import os 


# Limpa o terminal 
os.system("cls")

qt_pokemon = input(
    """
    Digite a quantidade desejada de pokemons que deseja trazer: 
    """
)

print("🔸 Iniciando ETL Pokémon...")

# Extração
print("1️⃣ Extraindo dados da PokéAPI...")
df_raw = extract_pokemon(qt_pokemon)

if df_raw.empty:
    print("⚠️ O DataFrame está vazio! Nenhum dado foi extraído.")
else:
    print("✅ DataFrame populado com sucesso!")



# Transformação
print("2️⃣ Transformando dados...")
df_clean = transform_data(df_raw)

# Carga
print("3️⃣ Carregando dados no SQL Server...")
load_to_sqlserver(df_clean)


print("🏁 ETL Pokémon finalizado com sucesso!")
