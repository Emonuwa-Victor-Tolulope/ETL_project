from src.extract import extract_data, create_raw_buffer
from src.transformation import transform, create_clean_buffer
from src.load import load_raw_data, load_clean_data

"""
    Main function to orchestrate the ETL workflow:
    1. Extract data from CSV.
    2. Load raw data into the staging table.
    3. Transform the data (clean, type conversions, calculate and create column, total_amount).
    4. Load cleaned data into the fact table.
"""
def main():
    file_path = r"C:\Users\Administrator\Documents\etl_batch_pipeline\data\orders.csv"
    # Extract
    df_raw = extract_data(file_path)
    print("Data extracted")
    
    #Load raw data in staging table
    raw_buffer = create_raw_buffer(df_raw)
    load_raw_data(raw_buffer)
    print("Raw data loaded")
    
    # Transform
    clean_data = transform(df_raw)
    print("Data cleaned")
    
    #Load transformed data in facts table
    clean_buffer = create_clean_buffer(clean_data)
    load_clean_data(clean_buffer)
    print("Clean data loaded")