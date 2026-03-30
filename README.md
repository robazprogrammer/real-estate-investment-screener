# Real Estate Investment Screener

This project is a Python-based real estate investment analysis tool designed to identify potential rental properties that meet user-defined cash flow criteria.

It evaluates active listings against rental comparables and financing assumptions to surface properties that may generate positive monthly income.

---

## Project Structure

RE Investment Tool/
│
├── investment_screener.py        # Main analysis script
├── actives.xlsx                  # Active listing data (MLS export)
├── rentaldata.xlsx               # Rental comparable data
├── investment_opportunities.xlsx # Output file (generated after running script)
├── 2025 Q1.xlsx                  # Supplemental dataset (optional)

---

## What the Tool Does

The script walks the user through a set of financial inputs and then:

1. Loads active listing data (actives.xlsx)
2. Loads rental comparable data (rentaldata.xlsx)
3. Matches properties to rental comps using:
   - Subdivision-level matching (preferred)
   - ZIP code + property characteristics fallback
4. Estimates monthly rental income
5. Calculates:
   - Mortgage payment
   - Total monthly expenses
   - Net monthly income
6. Filters properties that meet a target monthly income goal
7. Outputs and ranks qualifying investment opportunities

---

## Key Features

- User-defined investment constraints:
  - Maximum cash investment (down payment)
  - Loan amount
  - Interest rate
  - Monthly expenses
  - Target net income

- Intelligent rent estimation:
  - Subdivision match first
  - ZIP + beds/baths/sqft fallback

- Financial modeling:
  - Mortgage payment calculation
  - Cash flow analysis

- Results:
  - Ranked by highest net income
  - Exported to Excel for further review

---

## How to Run

Step 1: Install dependencies

pip install pandas numpy

Step 2: Run the script

python investment_screener.py

Step 3: Enter inputs when prompted

- Maximum cash investment
- Maximum loan amount
- Interest rate
- Monthly expenses
- Target net income

---

## Output

After execution:

- Results are displayed in the console
- A file named:

investment_opportunities.xlsx

is generated containing filtered and ranked deals

---

## Data Requirements

actives.xlsx must include fields such as:
- List Number
- Address components (House Number, Street, City, ZIP)
- List Price / FLP
- Beds / Baths
- SQFT
- Subdivision
- Property Type

rentaldata.xlsx must include:
- Address components
- Monthly rent
- Beds / Baths
- SQFT
- Subdivision
- ZIP Code

---

## Use Case

This tool is designed for:

- Real estate investors
- Agents analyzing rental opportunities
- Data-driven deal screening workflows

It allows users to quickly evaluate large volumes of listings and identify those that meet specific cash flow targets.

---

## Notes

- This tool assumes clean and consistent MLS-style data
- Rent estimates are based on nearest matching comparables and may vary in accuracy
- Mortgage calculations assume fixed-rate financing

---

## Future Enhancements

- Dynamic loan calculation per property
- Cap rate and ROI metrics
- Integration with live MLS feeds
- Web-based UI (Streamlit or dashboard)
- AI-assisted deal scoring

---

## Author

Robert Foreman  
Real Estate Broker | Data Analytics | EdTech Research  

GitHub: https://github.com/robazprogrammer
