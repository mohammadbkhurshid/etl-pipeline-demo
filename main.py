from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data

def run_etl():
    # Step 1: Extract data
    raw = extract_data()
    
    # Step 2: Transform data
    processed = transform_data(raw)
    load_data(processed)
    
# This is the main entry point of the ETL pipeline.
if __name__ == "__main__":
    run_etl()