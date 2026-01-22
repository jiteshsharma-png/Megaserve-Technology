import pandas as pd

algo_data = [
    {
        'Title': 'ALGO 1',
        'Subtitle': 'Balanced Option Selling: Delta Neutral & Directional',
        'Description': 'Combines delta-neutral positioning with directional bias for balanced risk-reward.',
        'Features': 'Intraday position closure, ATM and OTM option selling, Real-time risk management, Dynamic delta hedging',
        'Audited Alpha': '18% p.a.',
        'Max Drawdown': '10-15%',
        'Daily Win Rate': '~55-65%',
        'Margin Required': '₹1cr'
    },
    {
        'Title': 'ALGO 2',
        'Subtitle': 'ITM Directional + ATM Non-Directional',
        'Description': 'Hybrid approach combining ITM directional trades with ATM non-directional strategies.',
        'Features': 'ITM intrinsic value capture, ATM premium collection, Adaptive market regime detection, Multi-timeframe analysis',
        'Audited Alpha': '18% p.a.',
        'Max Drawdown': '10-15%',
        'Daily Win Rate': '~55-65%',
        'Margin Required': '₹1cr'
    },
    {
        'Title': 'ALGO 7',
        'Subtitle': 'Smart non-directional & directional Hybrid',
        'Description': 'High-conviction trades using ITM options combined with ATM hedging for optimal risk-reward.',
        'Features': 'Machine learning signal generation, Smart position scaling, Dynamic hedge adjustment, Volatility regime filters',
        'Audited Alpha': '18% p.a.',
        'Max Drawdown': '10-15%',
        'Daily Win Rate': '~55-65%',
        'Margin Required': '₹1cr'
    },
    {
        'Title': 'ALGO 8',
        'Subtitle': 'Overnight 1DTE Carry with direction on 30-50% Capital',
        'Description': 'Optimized overnight carry strategy using 1-day-to-expiry options with controlled capital allocation.',
        'Features': '1DTE premium capture, Overnight exposure, Overnight VAR management, Lowest expiry risk',
        'Audited Alpha': '22% p.a.',
        'Max Drawdown': '10-15%',
        'Daily Win Rate': '~65-75% (Expiry)',
        'Margin Required': '₹2cr'
    },
    {
        'Title': 'ALGO 15',
        'Subtitle': 'Intraday Directional Selling',
        'Description': 'Consistent intraday directional option selling throughout the week with systematic risk controls.',
        'Features': 'Daily directional signals, Intraday-only exposure, Momentum-based entries, Trailing stop optimization',
        'Audited Alpha': '18% p.a.',
        'Max Drawdown': '10-15%',
        'Daily Win Rate': '~55-65%',
        'Margin Required': '₹1cr'
    },
    {
        'Title': 'ALGO 19',
        'Subtitle': 'Full week directional option selling',
        'Description': 'Market-neutral delta hedging combined with strategic overnight carry positions.',
        'Features': 'Zero delta maintenance, Gamma scalping opportunities, Overnight premium optimization, Volatility arbitrage',
        'Audited Alpha': '22% p.a.',
        'Max Drawdown': '10-15%',
        'Daily Win Rate': '~65-75% (Expiry)',
        'Margin Required': '₹2cr'
    },
    {
        'Title': 'ALGO 102',
        'Subtitle': 'Premium Decay Focused ATM+OTM Selling',
        'Description': 'Optimizes theta decay by strategically selling ATM and OTM options with high time value.',
        'Features': 'Premium decay optimization, Volatility-based strike selection, Automated profit booking, Risk-adjusted position sizing',
        'Audited Alpha': '14% p.a.',
        'Max Drawdown': '8-10%',
        'Daily Win Rate': '~55-65%',
        'Margin Required': '₹1cr'
    }
]

df = pd.DataFrame(algo_data)

# Export to Excel
# Note: openpyxl is usually required for .xlsx export in pandas
output_file = 'Algorithm_Suite_Data.xlsx'
try:
    df.to_excel(output_file, index=False)
    print(f"Successfully generated {output_file}")
except Exception as e:
    print(f"Excel export failed: {e}. Falling back to CSV.")
    df.to_csv('Algorithm_Suite_Data.csv', index=False)
    print("Successfully generated Algorithm_Suite_Data.csv")
