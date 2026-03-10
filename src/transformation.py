import pandas as pd
import io

#Transforming data within the dataframe using pandas
def transform(df):
    df.drop_duplicates(inplace=True)
    df.dropna(subset=["product"],inplace=True)
    df["order_id"]= df["order_id"].astype(int)
    df["customer_id"]= df["customer_id"].astype(int)
    df["quantity"]= df["quantity"].astype(int)
    df["price"] = pd.to_numeric(df["price"].str.replace("$",""), errors="coerce")
    df["order_date"]=pd.to_datetime(df["order_date"],errors="coerce")
    df["total_amount"]= df["price"]*df["quantity"]
    return df

def create_clean_buffer(df):
    #Ensuring the column positions match table fact_orders in postgres
    df = df[["order_id", "customer_id", "product", "quantity", "price", "total_amount", "order_date"]]
    buffer = io.StringIO()
    df.to_csv(buffer, index=False)
    buffer.seek(0)
    return buffer
