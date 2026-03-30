import pandas as pd
import numpy as np

# -----------------------------
# Function: Mortgage Payment Calculation
# -----------------------------

def calculate_mortgage_payment(principal, annual_rate, term_years=30):
    monthly_rate = annual_rate / 12
    n_payments = term_years * 12
    payment = principal * (monthly_rate * (1 + monthly_rate) ** n_payments) / ((1 + monthly_rate) ** n_payments - 1)
    return payment

# -----------------------------
# Function: Run Investment Analysis
# -----------------------------

def run_investment_tool():
    # Step 1: User Inputs
    max_cash_investment = float(input("Enter maximum cash investment (down payment): "))
    max_loan_amount = float(input("Enter maximum loan amount: "))
    interest_rate = float(input("Enter mortgage interest rate (example: 7.5 for 7.5%): ")) / 100
    monthly_housing_expense = float(input("Enter additional monthly housing expenses (example: 200.50): "))
    target_net_income = float(input("Enter target net monthly income after all housing expenses (example: 1000.00): "))

    max_total_price = max_cash_investment + max_loan_amount

    # Step 2: Load Data
    sales_data = pd.read_csv('actives.csv', encoding='latin1')
    rental_data = pd.read_csv('rentaldata.csv', encoding='latin1')
    sales_data_original = sales_data.copy()  # Save original for counting listings

    # NEW: Print analyzing message immediately
    total_listings = len(sales_data_original)
    print(f"\n🔎 Analyzing {total_listings:,} Active Listings...\n")

    # Step 3: Build Addresses
    def build_address(row, house_num_col, compass_col, street_name_col, street_suffix_col, city_col, zip_col):
        parts = [str(row[house_num_col])]
        if pd.notnull(row[compass_col]):
            parts.append(str(row[compass_col]))
        parts.append(str(row[street_name_col]))
        if pd.notnull(row[street_suffix_col]):
            parts.append(str(row[street_suffix_col]))
        parts.append(str(row[city_col]))
        parts.append(str(row[zip_col]))
        return ' '.join(parts).upper()

    sales_data['Full Address'] = sales_data.apply(lambda row: build_address(
        row, 'House Number', 'Compass', 'Street Name', 'St Suffix', 'City', 'ZipCode'), axis=1)

    rental_data['Full Address'] = rental_data.apply(lambda row: build_address(
        row, 'House Number', 'Compass', 'Street Name', 'St Suffix', 'City/Town Code', 'Zip Code'), axis=1)

    # Step 4: Prepare Key Fields
    sales_data = sales_data[['List Number', 'Full Address', 'OLP', 'FLP', 'Beds', 'Baths', 'SQFT', 'Subdivision', 'ZipCode', 'Dwelling Type']]
    rental_data = rental_data[['Full Address', 'Lease Price/HiSeason', 'Mthly Rate Lo Season', '# Bedrooms', '# Bathrooms', 'Approx SQFT', 'Subdivision', 'Zip Code', 'Dwelling Type']]

    sales_data = sales_data.dropna(subset=['FLP'])
    rental_data = rental_data.dropna(subset=['Mthly Rate Lo Season', 'Approx SQFT'])

    sales_data = sales_data.rename(columns={'FLP': 'List Price'})
    sales_data['Beds'] = sales_data['Beds'].astype(float)
    sales_data['Baths'] = sales_data['Baths'].astype(float)
    sales_data['SQFT'] = sales_data['SQFT'].astype(float)
    rental_data['# Bedrooms'] = rental_data['# Bedrooms'].astype(float)
    rental_data['# Bathrooms'] = rental_data['# Bathrooms'].astype(float)
    rental_data['Approx SQFT'] = rental_data['Approx SQFT'].astype(float)
    rental_data['Monthly Rent'] = rental_data['Mthly Rate Lo Season']

    # Step 5: Match Rentals to Sales (Move matching function INSIDE)
    def find_estimated_rent_and_source(row):
        subdivision = str(row['Subdivision']).strip().upper()
        beds = row['Beds']
        baths = row['Baths']
        sqft = row['SQFT']

        subdivision_rentals = rental_data[
            (rental_data['Subdivision'].str.strip().str.upper() == subdivision) &
            (rental_data['# Bedrooms'] == beds) &
            (rental_data['# Bathrooms'] == baths) &
            (abs(rental_data['Approx SQFT'] - sqft) <= 100)
        ]

        if not subdivision_rentals.empty:
            median_rent = np.median(subdivision_rentals['Monthly Rent'])
            return median_rent, "Subdivision Match"

        zip_code = str(row['ZipCode']).strip()
        dwelling_type = str(row['Dwelling Type']).strip().upper()

        zip_rentals = rental_data[
            (rental_data['Zip Code'].astype(str).str.strip() == zip_code) &
            (rental_data['Dwelling Type'].str.strip().str.upper() == dwelling_type) &
            (rental_data['# Bedrooms'] == beds) &
            (rental_data['# Bathrooms'] == baths) &
            (abs(rental_data['Approx SQFT'] - sqft) <= 100)
        ]

        if not zip_rentals.empty:
            median_rent = np.median(zip_rentals['Monthly Rent'])
            return median_rent, "Zip Code Match"

        return np.nan, np.nan

    # Step 6: Filter and Calculate
    sales_data = sales_data[sales_data['List Price'] <= max_total_price].copy()

    sales_data[['Estimated Rent', 'Rent Source']] = sales_data.apply(find_estimated_rent_and_source, axis=1, result_type="expand")
    sales_data = sales_data.dropna(subset=['Estimated Rent'])

    sales_data['Mortgage Payment'] = sales_data['List Price'].apply(lambda x: calculate_mortgage_payment(max_loan_amount, interest_rate))
    sales_data['Total Monthly Expense'] = sales_data['Mortgage Payment'] + monthly_housing_expense
    sales_data['Net Monthly Income'] = sales_data['Estimated Rent'] - sales_data['Total Monthly Expense']

    sales_data['LP%'] = round(((sales_data['List Price'] - sales_data['OLP']) / sales_data['OLP']) * 100, 2)

    # Round dollar amounts
    sales_data['Mortgage Payment'] = sales_data['Mortgage Payment'].round(2)
    sales_data['Total Monthly Expense'] = sales_data['Total Monthly Expense'].round(2)
    sales_data['Net Monthly Income'] = sales_data['Net Monthly Income'].round(2)

    # Step 7: Filter on Target Net Income
    sales_data = sales_data[sales_data['Net Monthly Income'] >= target_net_income]

    # Step 8: Check if any matches
    if sales_data.empty:
        retry = input("\n❌ No matches for your target income. Want to try again? (Y/N): ")
        if retry.lower() == 'y':
            run_investment_tool()
        else:
            print("Goodbye!")
        return

    # Step 9: Output Results
    output = sales_data[['List Number', 'Full Address', 'List Price', 'Estimated Rent', 'Rent Source',
                         'Mortgage Payment', 'Total Monthly Expense', 'Net Monthly Income', 'LP%']]
    output = output.sort_values(by='Net Monthly Income', ascending=False)

    matches_found = len(output)
    print(f"✅ Finished. Found {matches_found:,} Matches.\n")

    # Print table without row indices
    print(output.to_string(index=False))

    # Save to CSV
    output.to_csv('investment_opportunities.csv', index=False)

# -----------------------------
# Start the Program
# -----------------------------

run_investment_tool()
