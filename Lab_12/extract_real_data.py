import zipfile
import os
import pandas as pd

def extract_and_split():
    datasets_dir = r"a:\Data Analytics 2_0\New Labs\Lab_12\Datasets"
    print("==================================================")
    print("EXTRACTING REAL KAGGLE DATASETS")
    print("==================================================")
    
    # 1. Extract all_stocks_5yr.csv
    stocks_zip = os.path.join(datasets_dir, "all_stocks_5yr.csv.zip")
    if os.path.exists(stocks_zip):
        print("Extracting all_stocks_5yr.csv.zip...")
        with zipfile.ZipFile(stocks_zip, 'r') as z:
            # Overwrite the mock stock file
            z.extractall(datasets_dir)
        print(" - Successfully extracted S&P 500 stock dataset.")
    else:
        print("all_stocks_5yr.csv.zip not found.")
        
    # 2. Extract DelayedFlights.csv
    flights_zip = os.path.join(datasets_dir, "DelayedFlights.csv.zip")
    if os.path.exists(flights_zip):
        print("Extracting DelayedFlights.csv.zip...")
        with zipfile.ZipFile(flights_zip, 'r') as z:
            z.extractall(datasets_dir)
        print(" - Successfully extracted DelayedFlights.csv.")
    else:
        print("DelayedFlights.csv.zip not found.")
        
    # 3. Extract rating.csv.zip
    ratings_zip = os.path.join(datasets_dir, "rating.csv.zip")
    if os.path.exists(ratings_zip):
        print("Extracting rating.csv.zip...")
        extracted_name = None
        with zipfile.ZipFile(ratings_zip, 'r') as z:
            file_list = z.namelist()
            print(f"Files inside zip: {file_list}")
            # Find the main csv file
            for f in file_list:
                if f.endswith('.csv'):
                    extracted_name = f
                    break
            z.extractall(datasets_dir)
        
        # If extracted successfully, let's split it into two batches for Task 13
        if extracted_name:
            extracted_path = os.path.join(datasets_dir, extracted_name)
            print(f"Extracted {extracted_name}. Splitting into ratings_batch1.csv and ratings_batch2.csv...")
            
            # Since ratings.csv might be very large (20M rows, ~500MB), we read it in chunks
            # and write the first 10M rows to batch 1, and the rest to batch 2
            batch1_path = os.path.join(datasets_dir, "ratings_batch1.csv")
            batch2_path = os.path.join(datasets_dir, "ratings_batch2.csv")
            
            chunk_size = 1000000
            total_rows = 0
            
            # Open output files
            first_chunk = True
            for chunk in pd.read_csv(extracted_path, chunksize=chunk_size):
                chunk_len = len(chunk)
                current_total = total_rows + chunk_len
                
                if current_total <= 10000000:
                    # Write entirely to batch 1
                    chunk.to_csv(batch1_path, index=False, mode='a', header=first_chunk)
                elif total_rows >= 10000000:
                    # Write entirely to batch 2
                    chunk.to_csv(batch2_path, index=False, mode='a', header=(total_rows == 10000000 or not os.path.exists(batch2_path)))
                else:
                    # Split chunk across batch 1 and batch 2
                    split_idx = 10000000 - total_rows
                    chunk.iloc[:split_idx].to_csv(batch1_path, index=False, mode='a', header=first_chunk)
                    chunk.iloc[split_idx:].to_csv(batch2_path, index=False, mode='a', header=True)
                
                total_rows = current_total
                first_chunk = False
                print(f"Processed {total_rows} rows...")
                
            print(f"Successfully split {total_rows} ratings into:")
            print(f" - {batch1_path}")
            print(f" - {batch2_path}")
            
            # Clean up raw extracted rating.csv to save space
            try:
                os.remove(extracted_path)
                print(f"Removed temporary raw file {extracted_name} to save space.")
            except Exception as e:
                print(f"Could not remove {extracted_name}: {e}")
    else:
        print("rating.csv.zip not found.")
        
    print("==================================================")
    print("EXTRACTION COMPLETE!")
    print("==================================================")

if __name__ == "__main__":
    extract_and_split()
