import pandas as pd
import io

"""Read CSV file from disk and return as pandas DataFrame."""
def extract_data(file_path):
    df= pd.read_csv(file_path)
    return df

"""Create a buffer so postgres can copy large rows directly.
This allows PostgreSQL to load large amounts of data efficiently,
using COPY directly from memory, avoiding intermediate disk writes."""
def create_raw_buffer(df):
    buffer=io.StringIO()
    df.to_csv(buffer,index=False)
    buffer.seek(0)
    return buffer