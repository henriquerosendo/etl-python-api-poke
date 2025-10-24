def transform_data(df):
    """
    Trata e transforma os dados extraídos da PokéAPI.
    """
    # Padroniza nomes(Colocando primeira letra em maiuscula)
    df['name'] = df['name'].str.capitalize()

    # Converte medidas para unidades padrão PT-BR
    df['height_m'] = df['height'] / 10   # decímetros → metros
    df['weight_kg'] = df['weight'] / 10  # hectogramas → kg

    # Seleciona e reordena colunas
    df = df[['id', 'name', 'types', 'height_m', 'weight_kg', 'base_experience']]
    return df
