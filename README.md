# EVA Calculator - Economic Value Added Analysis Tool

A comprehensive Streamlit-based calculator for computing Economic Value Added (EVA) for financial analysis and valuation purposes.

## Overview

This application provides a pure finance calculator for EVA (Economic Value Added) without interpretation, predictions, or AI features. It features two dashboards:

1. **1-Year EVA Calculator** - Calculate EVA for a single year
2. **3-Year Average EVA Calculator** - Calculate average EVA across three years

Each dashboard supports two WACC calculation modes:
- **Direct WACC Mode** - User enters WACC directly
- **Calculated WACC Mode** - Application calculates WACC from components

## Features

### Input Calculations

#### NOPAT (Net Operating Profit After Tax)
- **Inputs**: Operating Profit, Tax Rate (%)
- **Formula**: 
  - Tax Factor = 1 - (Tax Rate / 100)
  - NOPAT = Operating Profit × Tax Factor

#### Invested Capital
- **Inputs**: Borrowings, Reserves, Equity Capital, Cash
- **Formula**: Invested Capital = Borrowings + Reserves + Equity Capital - Cash

#### Cost of Equity (Calculated WACC Mode)
- **Formula**: Cost of Equity = Risk-Free Rate + Beta × (Market Return - Risk-Free Rate)
- **CAPM Model**: Standard capital asset pricing model

#### WACC (Calculated WACC Mode)
- **Formula**: WACC = (E/(D+E) × Cost of Equity) + (D/(D+E) × Cost of Debt × (1 - Tax Rate))
- **Where**:
  - E = Equity Capital
  - D = Borrowings (Debt)

#### EVA Calculation
- **Formula**: EVA = NOPAT - (Invested Capital × WACC)
- **Capital Charge**: Invested Capital × WACC

### Dashboard Features

#### Dashboard 1: 1-Year EVA Calculator
- Single year analysis
- Two WACC modes
- KPI cards showing NOPAT, Invested Capital, WACC, Capital Charge
- Detailed calculation table
- WACC breakdown (for calculated mode)

#### Dashboard 2: 3-Year Average EVA Calculator
- Data entry for 3 consecutive years
- Year-wise summary table
- 3-year average calculations
- Average EVA computed from average values
- Detailed average metrics display
- KPI cards for average metrics

### Output Format

All outputs include:
- **KPI Cards** - Key metrics displayed prominently
- **Tables** - Detailed calculation steps and results
- **Number Formatting**:
  - Large numbers displayed with commas (₹1,00,000.00)
  - Percentages displayed with % symbol
- **No Charts** - Pure calculator interface
- **No Interpretation** - Only numerical results, no commentary on value creation/destruction

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. Clone or download the repository
```bash
git clone <repository-url>
cd eva-calculator
```

2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

## Usage

### Running the Application

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

### Using the Calculator

#### Step 1: Configure via Sidebar
- Enter **Company Name**
- Select **Dashboard** (1-Year or 3-Year)
- Select **WACC Mode** (Direct or Calculated)

#### Step 2: Enter Input Data
- **Operating Metrics**: Operating Profit and Tax Rate
- **Capital Structure**: Borrowings, Reserves, Equity Capital, Cash
- **WACC Inputs**: Either direct WACC or components (Cost of Debt, Risk-Free Rate, Beta, Market Return)

#### Step 3: Review Results
- View KPI cards with calculated metrics
- Review detailed calculation table
- Analyze year-wise data (3-year dashboard)
- Check average metrics (3-year dashboard)

#### Step 4: Reset Data
- Use "🔄 Reset All Data" button to clear all inputs and start fresh

## Deployment Notes (Streamlit Community Cloud)

This project pins dependencies to versions with prebuilt wheels and includes a `runtime.txt` specifying **Python 3.11**. This avoids "installer returned a non-zero exit code" errors caused by `pandas`/`numpy` attempting source builds on newer default Python versions.

If you fork this repo:
- Keep `runtime.txt` at the project root (same level as `app.py`).
- Do not loosen the `pandas`/`numpy` pins below `pandas==2.2.2` / `numpy==1.26.4` without checking wheel availability for your target Python version.
- After any dependency change, use "Reboot app" (not just a redeploy) on Streamlit Cloud to clear the cached environment.

## File Structure

```
eva-calculator/
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies (pinned, wheel-only)
├── runtime.txt             # Pins Python 3.11 for Streamlit Cloud
├── README.md              # This file
├── .gitignore            # Git ignore rules
└── .streamlit/
    └── config.toml       # Streamlit configuration
```


## Function Reference

### Core Calculation Functions

#### `calculate_tax_factor(tax_rate)`
Calculates tax factor from tax rate percentage.
- **Parameter**: tax_rate (0-100)
- **Returns**: tax_factor (0-1)

#### `calculate_nopat(operating_profit, tax_factor)`
Calculates Net Operating Profit After Tax.
- **Parameters**: operating_profit, tax_factor
- **Returns**: NOPAT value

#### `calculate_invested_capital(borrowings, reserves, equity_capital, cash)`
Calculates total invested capital.
- **Parameters**: borrowings, reserves, equity_capital, cash
- **Returns**: Invested Capital value

#### `calculate_cost_of_equity(risk_free_rate, beta, market_return)`
Calculates cost of equity using CAPM.
- **Parameters**: risk_free_rate, beta, market_return (all percentages)
- **Returns**: Cost of Equity percentage

#### `calculate_wacc(cost_of_equity, cost_of_debt, equity, debt, tax_rate)`
Calculates Weighted Average Cost of Capital.
- **Parameters**: cost_of_equity (%), cost_of_debt (%), equity value, debt value, tax_rate (%)
- **Returns**: WACC percentage

#### `calculate_capital_charge(invested_capital, wacc)`
Calculates capital charge as product of invested capital and WACC.
- **Parameters**: invested_capital, wacc (%)
- **Returns**: Capital Charge value

#### `calculate_eva(nopat, capital_charge)`
Calculates Economic Value Added.
- **Parameters**: NOPAT, Capital Charge
- **Returns**: EVA value

#### `calculate_average_metrics(yearly_data)`
Calculates 3-year average metrics and EVA.
- **Parameter**: List of yearly data dictionaries
- **Returns**: Dictionary with all average metrics

## Input Ranges and Validation

| Input | Min | Max | Unit | Notes |
|-------|-----|-----|------|-------|
| Operating Profit | Any | Any | ₹ | Can be positive or negative |
| Tax Rate | 0 | 100 | % | Range 0-100% |
| Borrowings | 0 | Any | ₹ | Non-negative |
| Reserves | 0 | Any | ₹ | Non-negative |
| Equity Capital | 0 | Any | ₹ | Non-negative |
| Cash | 0 | Any | ₹ | Non-negative |
| WACC (Direct) | 0 | 50 | % | Range 0-50% |
| Cost of Debt | 0 | 50 | % | Range 0-50% |
| Risk-Free Rate | 0 | 20 | % | Range 0-20% |
| Beta | 0 | Any | - | Typically 0.5-3.0 |
| Market Return | 0 | 50 | % | Range 0-50% |

## Calculations - Detailed Examples

### Example 1: 1-Year EVA (Direct WACC)
```
Operating Profit: ₹100,000
Tax Rate: 30%
Tax Factor: 1 - 0.30 = 0.70
NOPAT: 100,000 × 0.70 = ₹70,000

Borrowings: ₹50,000
Reserves: ₹30,000
Equity Capital: ₹70,000
Cash: ₹20,000
Invested Capital: 50,000 + 30,000 + 70,000 - 20,000 = ₹130,000

WACC: 10%
Capital Charge: 130,000 × 0.10 = ₹13,000

EVA: 70,000 - 13,000 = ₹57,000
```

### Example 2: WACC Calculation
```
Cost of Equity: 5% + 1.2 × (12% - 5%) = 5% + 8.4% = 13.4%
Cost of Debt: 6%
Tax Rate: 30%

Equity: ₹70,000
Debt: ₹50,000
Total Value: ₹120,000

Equity Weight: 70,000 / 120,000 = 58.33%
Debt Weight: 50,000 / 120,000 = 41.67%

WACC = (0.5833 × 13.4%) + (0.4167 × 6% × 0.70)
WACC = 7.82% + 1.75% = 9.57%
```

## Technology Stack

- **Streamlit** - Web application framework
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computations

## Browser Compatibility

Tested and compatible with:
- Chrome/Chromium
- Firefox
- Safari
- Edge

## Performance

The application is optimized for:
- Instant calculations (< 100ms)
- Smooth user interface
- Responsive design for desktop and tablet
- Mobile-friendly layout

## Configuration

### Streamlit Settings (config.toml)

Configuration can be customized via `.streamlit/config.toml`:

```toml
[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#31333F"
font = "sans serif"

[client]
showErrorDetails = true

[logger]
level = "info"
```

## Troubleshooting

### App Won't Start
```bash
# Clear Streamlit cache
streamlit cache clear

# Try with verbose output
streamlit run app.py --logger.level=debug
```

### Performance Issues
- Close other applications
- Clear browser cache
- Check internet connection for Streamlit CDN

### Calculation Verification
- Verify input values carefully
- Double-check tax rate percentage
- Ensure WACC is in percentage format

## Limitations

1. **No Charts** - Pure calculator without visualizations
2. **No Predictions** - Historical data analysis only
3. **No Interpretation** - Results shown without commentary
4. **Single Currency** - Input/output in specified currency (₹)

## Future Enhancements

Potential additions (within calculator scope):
- More financial metrics (ROIC, spread, etc.)
- Historical data tracking
- Export to Excel/PDF
- Multiple company comparison
- Scenario analysis

## License

This project is provided as-is for educational and professional use.

## Author

Created for MBA Finance projects and professional financial analysis.

## Contact & Support

For issues, questions, or suggestions, please refer to the project repository.

---

**Version**: 1.0  
**Last Updated**: 2024  
**Currency**: Indian Rupees (₹)
