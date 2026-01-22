import pandas as pd

def load_data():
    """Load and preprocess raw data files."""
    # Load raw data
    lines_df = pd.read_csv('./data/formes-des-lignes-du-rfn.csv', sep=';', encoding='utf-8')
    stations_df = pd.read_csv('./data/gares-de-voyageurs.csv', sep=';', encoding='utf-8')
    stations_list_df = pd.read_csv('./data/liste-des-gares.csv', sep=';', encoding='utf-8')

    # Clean column names
    stations_list_df.columns = stations_list_df.columns.str.strip()

    # Rename columns for consistency
    stations_df.rename(columns={"Code(s) UIC": "CODE_UIC"}, inplace=True)

    # Convert to strings
    stations_list_df['CODE_UIC'] = stations_list_df['CODE_UIC'].astype(str)
    stations_df['CODE_UIC'] = stations_df['CODE_UIC'].astype(str)

    # Merge data
    merged_data = pd.merge(stations_list_df, stations_df, on="CODE_UIC", how="left")
    
    # Filter columns
    columns_to_keep = ["CODE_UIC", "LIBELLE", "CODE_LIGNE", "PK", "COMMUNE", "DEPARTEMEN", "Geo Shape"]
    filtered_data = merged_data[columns_to_keep]

    # Save processed data
    filtered_data.to_csv('./data/processed_data.csv', index=False, sep=';')
    print(filtered_data)
    return filtered_data
