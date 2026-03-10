from src.connect import connection

#Loading raw data(in buffer form) into staging table
def load_raw_data(raw_buffer):
    conn = connection()
    cursor = conn.cursor()
    # raw_buffer is a StringIO object
    cursor.copy_expert("""
        COPY staging_customers_orders
        (order_id, customer_id, product, quantity, price, order_date)
        FROM STDIN WITH CSV HEADER
    """, raw_buffer)
    conn.commit()
    cursor.close()
    conn.close()

#Loading clean/transformed data(in buffer form) into fact table
def load_clean_data(clean_buffer):
    conn = connection()
    cursor = conn.cursor()
    cursor.copy_expert("""
        COPY fact_orders
        (order_id, customer_id, product, quantity, price, total_amount, order_date)
        FROM STDIN WITH CSV HEADER
    """, clean_buffer)
    conn.commit()
    cursor.close()
    conn.close()
        
