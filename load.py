import pyodbc

def load_to_sqlserver(df):
    """
    Carrega os dados transformados para uma tabela SQL Server.
    """
    server = "RosendoPc\\SQLEXPRESS"  # 🔹 Ajuste o nome do seu servidor
    database = "AnalyticsPokemonDB"          # 🔹 Banco que você criou
    driver = "{SQL Server}"

    conn = pyodbc.connect(
        f"Driver={driver};"
        f"Server={server};"
        f"Database={database};"
        f"Trusted_Connection=yes;"
    )
    cursor = conn.cursor()
    print("🔹 Conectado ao SQL Server com sucesso.")

    # Limpa tabela (opcional)
    cursor.execute("DELETE FROM Pokemons")
    conn.commit()

    # Insere registros
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO Pokemons (id, name, types, height_m, weight_kg, base_experience)
            VALUES (?, ?, ?, ?, ?, ?)
        """, row['id'], row['name'], row['types'], row['height_m'], row['weight_kg'], row['base_experience'])

    conn.commit()
    print(f"✅ {len(df)} registros inseridos na tabela Pokemons.")
    conn.close()
