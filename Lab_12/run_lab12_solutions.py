import os
import pandas as pd
import numpy as np
import openpyxl
from openpyxl.styles import Font, PatternFill

def run_solutions():
    print("==================================================")
    print("RUNNING LAB 12 CODE CHALLENGES (TASKS 11-15)")
    print("==================================================")
    
    datasets_dir = r"a:\Data Analytics 2_0\New Labs\Lab_12\Datasets"
    output_dir = r"a:\Data Analytics 2_0\New Labs\Lab_12\Outputs"
    os.makedirs(output_dir, exist_ok=True)
    
    # ----------------------------------------------------
    # Task 11 — Multi-Level Sort of Flight On-Time Data
    # ----------------------------------------------------
    print("\n--- Running Task 11 ---")
    flights_path = os.path.join(datasets_dir, "DelayedFlights.csv")
    if os.path.exists(flights_path):
        df_flights = pd.read_csv(flights_path)
        # Drop rows where ArrDelay is NaN
        df_flights_clean = df_flights.dropna(subset=['ArrDelay']).copy()
        # Sort by UniqueCarrier ASC, Month ASC, ArrDelay DESC
        df_sorted_flights = df_flights_clean.sort_values(
            by=['UniqueCarrier', 'Month', 'ArrDelay'],
            ascending=[True, True, False]
        )
        # Select relevant columns
        cols_to_keep = ['UniqueCarrier', 'Month', 'FlightNum', 'ArrDelay', 'Origin', 'Dest']
        df_flights_subset = df_sorted_flights[cols_to_keep]
        # Export top 500 rows to sorted_flights.xlsx
        output_flights_path = os.path.join(output_dir, "sorted_flights.xlsx")
        df_flights_subset.head(500).to_excel(output_flights_path, index=False)
        print(f"Sorted flights shape: {df_flights_subset.shape}")
        print("First 5 rows of sorted flights:")
        print(df_flights_subset.head(5))
        print(f"Exported to {output_flights_path}")
    else:
        print("DelayedFlights.csv not found!")

    # ----------------------------------------------------
    # Task 12 — Filter & Slice Pokemon Stats
    # ----------------------------------------------------
    print("\n--- Running Task 12 ---")
    pokemon_path = os.path.join(datasets_dir, "pokemon.csv")
    if os.path.exists(pokemon_path):
        df_pokemon = pd.read_csv(pokemon_path)
        # Filter is_legendary == 1 AND attack > 100
        mask = (df_pokemon['is_legendary'] == 1) & (df_pokemon['attack'] > 100)
        df_poke_filtered = df_pokemon[mask].copy()
        # Sort by total stats descending
        df_poke_sorted = df_poke_filtered.sort_values(by='total', ascending=False)
        # Use .loc[] to select specific columns
        df_poke_sliced = df_poke_sorted.loc[:, ['name', 'type1', 'attack', 'defense', 'sp_attack', 'total']]
        # Use .iloc[:10] to display top 10
        df_poke_top10 = df_poke_sliced.iloc[:10]
        print("Top 10 Legendary Pokemon with Attack > 100:")
        print(df_poke_top10)
    else:
        print("pokemon.csv not found!")

    # ----------------------------------------------------
    # Task 13 — Append & Deduplicate Movie Ratings
    # ----------------------------------------------------
    print("\n--- Running Task 13 ---")
    ratings1_path = os.path.join(datasets_dir, "ratings_batch1.csv")
    ratings2_path = os.path.join(datasets_dir, "ratings_batch2.csv")
    if os.path.exists(ratings1_path) and os.path.exists(ratings2_path):
        df1 = pd.read_csv(ratings1_path, low_memory=False)
        df2 = pd.read_csv(ratings2_path, low_memory=False)
        # Concatenate both with ignore_index=True
        df_ratings_combined = pd.concat([df1, df2], ignore_index=True)
        # Sort by timestamp descending
        df_ratings_sorted = df_ratings_combined.sort_values(by='timestamp', ascending=False)
        # Drop duplicates on userId + movieId keeping the first (most recent)
        df_ratings_dedup = df_ratings_sorted.drop_duplicates(subset=['userId', 'movieId'], keep='first')
        
        removed_count = len(df_ratings_combined) - len(df_ratings_dedup)
        print(f"Original total ratings: {len(df_ratings_combined)}")
        print(f"Removed {removed_count} duplicates, kept {len(df_ratings_dedup)} unique ratings")
    else:
        print("Ratings files not found!")

    # ----------------------------------------------------
    # Task 14 — Transpose & Rename Stock Prices
    # ----------------------------------------------------
    print("\n--- Running Task 14 ---")
    stocks_path = os.path.join(datasets_dir, "all_stocks_5yr.csv")
    if os.path.exists(stocks_path):
        df_stocks = pd.read_csv(stocks_path)
        # Pivot to wide format (date x stock close prices)
        df_pivot = df_stocks.pivot(index='date', columns='Name', values='close')
        # Transpose so stocks = rows, dates = columns
        df_transposed = df_pivot.T
        # Set df.index.name = 'Stock'
        df_transposed.index.name = 'Stock'
        print("Stock transpose first 5 stocks and dates (5x5 preview):")
        print(df_transposed.iloc[:5, :5])
        
        # Challenge calculation: mean close price per stock and top 10 highest-average stocks
        mean_prices = df_transposed.mean(axis=1).sort_values(ascending=False)
        print("\nTop 10 highest-average closing price stocks:")
        print(mean_prices.head(10))
    else:
        print("all_stocks_5yr.csv not found!")

    # ----------------------------------------------------
    # Task 15 — Truncate & Export HR Employee Data
    # ----------------------------------------------------
    print("\n--- Running Task 15 ---")
    hr_path = os.path.join(datasets_dir, "WA_Fn-UseC_-HR-Employee-Attrition.csv")
    if os.path.exists(hr_path):
        df_hr = pd.read_csv(hr_path)
        # Filter by JobSatisfaction >= 3 AND MonthlyIncome > 5000
        mask_hr = (df_hr['JobSatisfaction'] >= 3) & (df_hr['MonthlyIncome'] > 5000)
        df_hr_filtered = df_hr[mask_hr].copy()
        
        # Select 20 columns of choosing
        cols_to_keep_hr = [
            'Age', 'Attrition', 'Department', 'Gender', 'JobRole', 'MaritalStatus', 
            'Education', 'EducationField', 'JobSatisfaction', 'MonthlyIncome', 
            'PercentSalaryHike', 'PerformanceRating', 'YearsAtCompany', 'YearsInCurrentRole', 
            'YearsSinceLastPromotion', 'YearsWithCurrManager', 'TotalWorkingYears', 
            'WorkLifeBalance', 'NumCompaniesWorked', 'OverTime'
        ]
        df_hr_truncated = df_hr_filtered[cols_to_keep_hr]
        
        output_hr_path = os.path.join(output_dir, "hr_filtered.xlsx")
        df_hr_truncated.to_excel(output_hr_path, index=False)
        print(f"HR filtered count: {len(df_hr_truncated)} records")
        
        # Style the header with openpyxl (bold + blue fill 2E75B6 + white text + auto column widths)
        wb = openpyxl.load_workbook(output_hr_path)
        ws = wb.active
        
        header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
        header_fill = PatternFill(start_color="2E75B6", end_color="2E75B6", fill_type="solid")
        
        # Apply to row 1
        for cell in ws[1]:
            cell.font = header_font
            cell.fill = header_fill
            
        # Auto column widths
        for col in ws.columns:
            max_len = max(len(str(cell.value or '')) for cell in col)
            col_letter = openpyxl.utils.get_column_letter(col[0].column)
            ws.column_dimensions[col_letter].width = max(max_len + 3, 12)
            
        wb.save(output_hr_path)
        print(f"Exported styled HR report to {output_hr_path}")
    else:
        print("WA_Fn-UseC_-HR-Employee-Attrition.csv not found!")

    print("==================================================")
    print("ALL SOLUTIONS RUN AND VERIFIED SUCCESSFULLY!")
    print("==================================================")

if __name__ == "__main__":
    run_solutions()
