import streamlit as st
import pandas as pd
import numpy as np

# Page configuration
st.set_page_config(
    page_title="EVA Calculator",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .kpi-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .kpi-value {
        font-size: 24px;
        font-weight: bold;
        color: #1f77b4;
    }
    .kpi-label {
        font-size: 14px;
        color: #666;
        margin-top: 10px;
    }
    .result-table {
        width: 100%;
        border-collapse: collapse;
    }
    </style>
""", unsafe_allow_html=True)

# =====================
# CALCULATION FUNCTIONS
# =====================

def calculate_tax_factor(tax_rate):
    """Calculate tax factor from tax rate percentage"""
    return 1 - (tax_rate / 100)

def calculate_nopat(operating_profit, tax_factor):
    """Calculate NOPAT = Operating Profit × Tax Factor"""
    return operating_profit * tax_factor

def calculate_invested_capital(borrowings, reserves, equity_capital, cash):
    """Calculate Invested Capital = Borrowings + Reserves + Equity Capital - Cash"""
    return borrowings + reserves + equity_capital - cash

def calculate_cost_of_equity(risk_free_rate, beta, market_return):
    """Calculate Cost of Equity using CAPM formula"""
    return risk_free_rate + beta * (market_return - risk_free_rate)

def calculate_wacc(cost_of_equity, cost_of_debt, equity, debt, tax_rate):
    """
    Calculate WACC
    WACC = (E/(D+E) × Cost of Equity) + (D/(D+E) × Cost of Debt × (1 - Tax Rate))
    """
    total_value = equity + debt
    if total_value == 0:
        return 0
    
    equity_weight = equity / total_value
    debt_weight = debt / total_value
    tax_factor = 1 - (tax_rate / 100)
    
    wacc = (equity_weight * cost_of_equity) + (debt_weight * cost_of_debt * tax_factor)
    return wacc

def calculate_capital_charge(invested_capital, wacc):
    """Calculate Capital Charge = Invested Capital × WACC"""
    return invested_capital * (wacc / 100)

def calculate_eva(nopat, capital_charge):
    """Calculate EVA = NOPAT - Capital Charge"""
    return nopat - capital_charge

def calculate_average_metrics(yearly_data):
    """
    Calculate average metrics from 3-year data
    Returns averages and calculated EVA
    """
    avg_operating_profit = np.mean([y['operating_profit'] for y in yearly_data])
    avg_tax_rate = np.mean([y['tax_rate'] for y in yearly_data])
    avg_tax_factor = calculate_tax_factor(avg_tax_rate)
    avg_nopat = calculate_nopat(avg_operating_profit, avg_tax_factor)
    
    avg_borrowings = np.mean([y['borrowings'] for y in yearly_data])
    avg_reserves = np.mean([y['reserves'] for y in yearly_data])
    avg_equity_capital = np.mean([y['equity_capital'] for y in yearly_data])
    avg_cash = np.mean([y['cash'] for y in yearly_data])
    avg_invested_capital = calculate_invested_capital(
        avg_borrowings, avg_reserves, avg_equity_capital, avg_cash
    )
    
    avg_wacc = np.mean([y['wacc'] for y in yearly_data])
    avg_capital_charge = calculate_capital_charge(avg_invested_capital, avg_wacc)
    avg_eva = calculate_eva(avg_nopat, avg_capital_charge)
    
    return {
        'avg_operating_profit': avg_operating_profit,
        'avg_tax_rate': avg_tax_rate,
        'avg_tax_factor': avg_tax_factor,
        'avg_nopat': avg_nopat,
        'avg_borrowings': avg_borrowings,
        'avg_reserves': avg_reserves,
        'avg_equity_capital': avg_equity_capital,
        'avg_cash': avg_cash,
        'avg_invested_capital': avg_invested_capital,
        'avg_wacc': avg_wacc,
        'avg_capital_charge': avg_capital_charge,
        'avg_eva': avg_eva
    }

# =====================
# SIDEBAR CONFIGURATION
# =====================

st.sidebar.title("⚙️ Configuration")

# Company name input
company_name = st.sidebar.text_input("Company Name", value="ABC Company")

# Dashboard selection
dashboard_option = st.sidebar.radio(
    "Select Dashboard",
    ["1-Year EVA Calculator", "3-Year Average EVA Calculator"],
    key="dashboard_select"
)

# WACC mode selection
wacc_mode = st.sidebar.radio(
    "WACC Calculation Mode",
    ["Direct WACC Input", "Calculated WACC"],
    key="wacc_mode_select"
)

# Reset button
if st.sidebar.button("🔄 Reset All Data", use_container_width=True):
    st.session_state.clear()
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.markdown("**EVA Calculator v1.0**")
st.sidebar.markdown("Pure Finance Calculator for Economic Value Added")

# =====================
# DASHBOARD 1: ONE-YEAR
# =====================

if dashboard_option == "1-Year EVA Calculator":
    st.title(f"📊 1-Year EVA Calculator - {company_name}")
    
    # Create columns for input section
    col1, col2, col3 = st.columns(3)
    
    # Common inputs (both modes)
    with col1:
        st.subheader("📈 Operating Metrics")
        operating_profit = st.number_input(
            "Operating Profit (₹)",
            value=1000000.0,
            step=10000.0,
            format="%.2f"
        )
        tax_rate = st.number_input(
            "Tax Rate (%)",
            value=30.0,
            min_value=0.0,
            max_value=100.0,
            step=0.1,
            format="%.2f"
        )
    
    with col2:
        st.subheader("💳 Capital Structure")
        borrowings = st.number_input(
            "Borrowings (₹)",
            value=500000.0,
            step=10000.0,
            format="%.2f"
        )
        reserves = st.number_input(
            "Reserves (₹)",
            value=300000.0,
            step=10000.0,
            format="%.2f"
        )
        equity_capital = st.number_input(
            "Equity Capital (₹)",
            value=700000.0,
            step=10000.0,
            format="%.2f"
        )
        cash = st.number_input(
            "Cash (₹)",
            value=200000.0,
            step=10000.0,
            format="%.2f"
        )
    
    # WACC inputs based on mode
    with col3:
        if wacc_mode == "Direct WACC Input":
            st.subheader("💰 WACC Input")
            wacc = st.number_input(
                "WACC (%)",
                value=10.0,
                min_value=0.0,
                max_value=50.0,
                step=0.1,
                format="%.2f"
            )
        else:  # Calculated WACC
            st.subheader("💰 WACC Components")
            cost_of_debt = st.number_input(
                "Cost of Debt (%)",
                value=6.0,
                min_value=0.0,
                max_value=50.0,
                step=0.1,
                format="%.2f"
            )
            risk_free_rate = st.number_input(
                "Risk-Free Rate (%)",
                value=5.0,
                min_value=0.0,
                max_value=20.0,
                step=0.1,
                format="%.2f"
            )
            beta = st.number_input(
                "Beta",
                value=1.2,
                min_value=0.0,
                step=0.1,
                format="%.2f"
            )
            market_return = st.number_input(
                "Market Return (%)",
                value=12.0,
                min_value=0.0,
                max_value=50.0,
                step=0.1,
                format="%.2f"
            )
    
    # =====================
    # CALCULATIONS - ONE YEAR
    # =====================
    
    st.markdown("---")
    
    # Calculate metrics
    tax_factor = calculate_tax_factor(tax_rate)
    nopat = calculate_nopat(operating_profit, tax_factor)
    invested_capital = calculate_invested_capital(borrowings, reserves, equity_capital, cash)
    
    if wacc_mode == "Calculated WACC":
        cost_of_equity = calculate_cost_of_equity(risk_free_rate, beta, market_return)
        wacc = calculate_wacc(cost_of_equity, cost_of_debt, equity_capital, borrowings, tax_rate)
    
    capital_charge = calculate_capital_charge(invested_capital, wacc)
    eva = calculate_eva(nopat, capital_charge)
    
    # Display KPI Cards
    st.subheader("📊 EVA Calculation Results")
    
    kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
    
    with kpi_col1:
        st.metric(
            "NOPAT",
            f"₹{nopat:,.2f}",
            help="Net Operating Profit After Tax"
        )
    
    with kpi_col2:
        st.metric(
            "Invested Capital",
            f"₹{invested_capital:,.2f}",
            help="Total Invested Capital"
        )
    
    with kpi_col3:
        st.metric(
            "WACC",
            f"{wacc:.2f}%",
            help="Weighted Average Cost of Capital"
        )
    
    with kpi_col4:
        st.metric(
            "Capital Charge",
            f"₹{capital_charge:,.2f}",
            help="Capital Charge = Invested Capital × WACC"
        )
    
    # Main EVA result
    st.markdown("---")
    eva_col1, eva_col2, eva_col3 = st.columns([1, 2, 1])
    
    with eva_col2:
        eva_color = "#2ecc71" if eva >= 0 else "#e74c3c"
        st.markdown(f"""
        <div style="background-color: {eva_color}; color: white; padding: 30px; border-radius: 10px; text-align: center;">
            <h3>Economic Value Added (EVA)</h3>
            <h1 style="margin: 10px 0;">₹{eva:,.2f}</h1>
        </div>
        """, unsafe_allow_html=True)
    
    # Detailed calculations table
    st.markdown("---")
    st.subheader("📋 Calculation Details")
    
    details_data = {
        "Metric": [
            "Operating Profit",
            "Tax Rate",
            "Tax Factor",
            "NOPAT",
            "",
            "Borrowings",
            "Reserves",
            "Equity Capital",
            "Cash",
            "Invested Capital",
            "",
            "WACC",
            "Capital Charge",
            "",
            "EVA"
        ],
        "Value": [
            f"₹{operating_profit:,.2f}",
            f"{tax_rate:.2f}%",
            f"{tax_factor:.4f}",
            f"₹{nopat:,.2f}",
            "",
            f"₹{borrowings:,.2f}",
            f"₹{reserves:,.2f}",
            f"₹{equity_capital:,.2f}",
            f"₹{cash:,.2f}",
            f"₹{invested_capital:,.2f}",
            "",
            f"{wacc:.2f}%",
            f"₹{capital_charge:,.2f}",
            "",
            f"₹{eva:,.2f}"
        ]
    }
    
    details_df = pd.DataFrame(details_data)
    st.table(details_df)
    
    # Show WACC calculation details if calculated mode
    if wacc_mode == "Calculated WACC":
        st.markdown("---")
        st.subheader("🧮 WACC Calculation Details")
        
        wacc_details = {
            "Component": [
                "Risk-Free Rate",
                "Beta",
                "Market Return",
                "Market Risk Premium",
                "Cost of Equity",
                "",
                "Cost of Debt",
                "Tax Rate",
                "After-Tax Cost of Debt",
                "",
                "Equity",
                "Debt (Borrowings)",
                "Total Value",
                "Equity Weight",
                "Debt Weight",
                "",
                "WACC"
            ],
            "Value": [
                f"{risk_free_rate:.2f}%",
                f"{beta:.2f}",
                f"{market_return:.2f}%",
                f"{market_return - risk_free_rate:.2f}%",
                f"{cost_of_equity:.2f}%",
                "",
                f"{cost_of_debt:.2f}%",
                f"{tax_rate:.2f}%",
                f"{cost_of_debt * (1 - tax_rate/100):.2f}%",
                "",
                f"₹{equity_capital:,.2f}",
                f"₹{borrowings:,.2f}",
                f"₹{equity_capital + borrowings:,.2f}",
                f"{(equity_capital / (equity_capital + borrowings) * 100) if (equity_capital + borrowings) != 0 else 0.0:.2f}%",
                f"{(borrowings / (equity_capital + borrowings) * 100) if (equity_capital + borrowings) != 0 else 0.0:.2f}%",
                "",
                f"{wacc:.2f}%"
            ]
        }
        
        wacc_df = pd.DataFrame(wacc_details)
        st.table(wacc_df)

# =====================
# DASHBOARD 2: 3-YEAR
# =====================

else:  # 3-Year Average EVA Calculator
    st.title(f"📊 3-Year Average EVA Calculator - {company_name}")
    
    # Year selection
    years = ["Year 1", "Year 2", "Year 3"]
    yearly_data = []
    year_results = []
    
    # Create tabs for each year
    tab1, tab2, tab3 = st.tabs(years)
    
    tabs = [tab1, tab2, tab3]
    
    for year_idx, tab in enumerate(tabs):
        with tab:
            st.subheader(f"📈 {years[year_idx]} Data Entry")
            
            col1, col2, col3 = st.columns(3)
            
            # Common inputs
            with col1:
                st.write("**Operating Metrics**")
                operating_profit = st.number_input(
                    "Operating Profit (₹)",
                    value=1000000.0 * (1 + year_idx * 0.1),
                    step=10000.0,
                    format="%.2f",
                    key=f"op_profit_{year_idx}"
                )
                tax_rate = st.number_input(
                    "Tax Rate (%)",
                    value=30.0,
                    min_value=0.0,
                    max_value=100.0,
                    step=0.1,
                    format="%.2f",
                    key=f"tax_rate_{year_idx}"
                )
            
            with col2:
                st.write("**Capital Structure**")
                borrowings = st.number_input(
                    "Borrowings (₹)",
                    value=500000.0,
                    step=10000.0,
                    format="%.2f",
                    key=f"borrowings_{year_idx}"
                )
                reserves = st.number_input(
                    "Reserves (₹)",
                    value=300000.0,
                    step=10000.0,
                    format="%.2f",
                    key=f"reserves_{year_idx}"
                )
                equity_capital = st.number_input(
                    "Equity Capital (₹)",
                    value=700000.0,
                    step=10000.0,
                    format="%.2f",
                    key=f"equity_capital_{year_idx}"
                )
                cash = st.number_input(
                    "Cash (₹)",
                    value=200000.0,
                    step=10000.0,
                    format="%.2f",
                    key=f"cash_{year_idx}"
                )
            
            # WACC inputs
            with col3:
                if wacc_mode == "Direct WACC Input":
                    st.write("**WACC Input**")
                    wacc = st.number_input(
                        "WACC (%)",
                        value=10.0 + (year_idx * 0.5),
                        min_value=0.0,
                        max_value=50.0,
                        step=0.1,
                        format="%.2f",
                        key=f"wacc_{year_idx}"
                    )
                else:
                    st.write("**WACC Components**")
                    cost_of_debt = st.number_input(
                        "Cost of Debt (%)",
                        value=6.0,
                        min_value=0.0,
                        max_value=50.0,
                        step=0.1,
                        format="%.2f",
                        key=f"cost_debt_{year_idx}"
                    )
                    risk_free_rate = st.number_input(
                        "Risk-Free Rate (%)",
                        value=5.0,
                        min_value=0.0,
                        max_value=20.0,
                        step=0.1,
                        format="%.2f",
                        key=f"rfr_{year_idx}"
                    )
                    beta = st.number_input(
                        "Beta",
                        value=1.2,
                        min_value=0.0,
                        step=0.1,
                        format="%.2f",
                        key=f"beta_{year_idx}"
                    )
                    market_return = st.number_input(
                        "Market Return (%)",
                        value=12.0,
                        min_value=0.0,
                        max_value=50.0,
                        step=0.1,
                        format="%.2f",
                        key=f"market_return_{year_idx}"
                    )
            
            # Calculate metrics for this year
            tax_factor = calculate_tax_factor(tax_rate)
            nopat = calculate_nopat(operating_profit, tax_factor)
            invested_capital = calculate_invested_capital(borrowings, reserves, equity_capital, cash)
            
            if wacc_mode == "Calculated WACC":
                cost_of_equity = calculate_cost_of_equity(risk_free_rate, beta, market_return)
                wacc = calculate_wacc(cost_of_equity, cost_of_debt, equity_capital, borrowings, tax_rate)
            
            capital_charge = calculate_capital_charge(invested_capital, wacc)
            eva = calculate_eva(nopat, capital_charge)
            
            # Store yearly data
            yearly_data.append({
                'year': years[year_idx],
                'operating_profit': operating_profit,
                'tax_rate': tax_rate,
                'nopat': nopat,
                'borrowings': borrowings,
                'reserves': reserves,
                'equity_capital': equity_capital,
                'cash': cash,
                'invested_capital': invested_capital,
                'wacc': wacc,
                'capital_charge': capital_charge,
                'eva': eva
            })
            
            # Display yearly results
            st.markdown("---")
            st.write(f"**{years[year_idx]} Results**")
            
            result_col1, result_col2, result_col3, result_col4 = st.columns(4)
            
            with result_col1:
                st.metric("NOPAT", f"₹{nopat:,.2f}")
            with result_col2:
                st.metric("Invested Capital", f"₹{invested_capital:,.2f}")
            with result_col3:
                st.metric("WACC", f"{wacc:.2f}%")
            with result_col4:
                st.metric("EVA", f"₹{eva:,.2f}")
    
    # =====================
    # YEAR-WISE SUMMARY TABLE
    # =====================
    
    st.markdown("---")
    st.subheader("📋 Year-Wise Summary")
    
    summary_data = {
        "Year": [d['year'] for d in yearly_data],
        "Operating Profit (₹)": [f"₹{d['operating_profit']:,.2f}" for d in yearly_data],
        "Tax Rate (%)": [f"{d['tax_rate']:.2f}%" for d in yearly_data],
        "NOPAT (₹)": [f"₹{d['nopat']:,.2f}" for d in yearly_data],
        "Invested Capital (₹)": [f"₹{d['invested_capital']:,.2f}" for d in yearly_data],
        "WACC (%)": [f"{d['wacc']:.2f}%" for d in yearly_data],
        "Capital Charge (₹)": [f"₹{d['capital_charge']:,.2f}" for d in yearly_data],
        "EVA (₹)": [f"₹{d['eva']:,.2f}" for d in yearly_data]
    }
    
    summary_df = pd.DataFrame(summary_data)
    st.table(summary_df)
    
    # =====================
    # 3-YEAR AVERAGE CALCULATION
    # =====================
    
    st.markdown("---")
    st.subheader("📊 3-Year Average EVA")
    
    averages = calculate_average_metrics(yearly_data)
    
    # Display average KPI cards
    avg_col1, avg_col2, avg_col3, avg_col4 = st.columns(4)
    
    with avg_col1:
        st.metric(
            "Avg NOPAT",
            f"₹{averages['avg_nopat']:,.2f}",
            help="Average Net Operating Profit After Tax"
        )
    
    with avg_col2:
        st.metric(
            "Avg Invested Capital",
            f"₹{averages['avg_invested_capital']:,.2f}",
            help="Average Total Invested Capital"
        )
    
    with avg_col3:
        st.metric(
            "Avg WACC",
            f"{averages['avg_wacc']:.2f}%",
            help="Average Weighted Average Cost of Capital"
        )
    
    with avg_col4:
        st.metric(
            "Avg Capital Charge",
            f"₹{averages['avg_capital_charge']:,.2f}",
            help="Average Capital Charge"
        )
    
    # Main average EVA result
    st.markdown("---")
    avg_eva_col1, avg_eva_col2, avg_eva_col3 = st.columns([1, 2, 1])
    
    with avg_eva_col2:
        eva_color = "#2ecc71" if averages['avg_eva'] >= 0 else "#e74c3c"
        st.markdown(f"""
        <div style="background-color: {eva_color}; color: white; padding: 30px; border-radius: 10px; text-align: center;">
            <h3>3-Year Average EVA</h3>
            <h1 style="margin: 10px 0;">₹{averages['avg_eva']:,.2f}</h1>
        </div>
        """, unsafe_allow_html=True)
    
    # Detailed averages table
    st.markdown("---")
    st.subheader("📋 Average Calculation Details")
    
    avg_details_data = {
        "Metric": [
            "Avg Operating Profit",
            "Avg Tax Rate",
            "Avg Tax Factor",
            "Avg NOPAT",
            "",
            "Avg Borrowings",
            "Avg Reserves",
            "Avg Equity Capital",
            "Avg Cash",
            "Avg Invested Capital",
            "",
            "Avg WACC",
            "Avg Capital Charge",
            "",
            "3-Year Average EVA"
        ],
        "Value": [
            f"₹{averages['avg_operating_profit']:,.2f}",
            f"{averages['avg_tax_rate']:.2f}%",
            f"{averages['avg_tax_factor']:.4f}",
            f"₹{averages['avg_nopat']:,.2f}",
            "",
            f"₹{averages['avg_borrowings']:,.2f}",
            f"₹{averages['avg_reserves']:,.2f}",
            f"₹{averages['avg_equity_capital']:,.2f}",
            f"₹{averages['avg_cash']:,.2f}",
            f"₹{averages['avg_invested_capital']:,.2f}",
            "",
            f"{averages['avg_wacc']:.2f}%",
            f"₹{averages['avg_capital_charge']:,.2f}",
            "",
            f"₹{averages['avg_eva']:,.2f}"
        ]
    }
    
    avg_details_df = pd.DataFrame(avg_details_data)
    st.table(avg_details_df)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; font-size: 12px;">
    <p>EVA Calculator | Economic Value Added Analysis Tool</p>
    <p>Last Updated: 2024</p>
</div>
""", unsafe_allow_html=True)
