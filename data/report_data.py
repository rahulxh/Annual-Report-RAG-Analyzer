"""
Sample Annual Report Data — Reliance Industries FY2023
Used as pre-loaded knowledge base for the RAG system.
Replace or extend by uploading real PDFs via the browser.
"""

REPORT_DOCUMENTS = [
    # ── Company Overview ──
    {
        "id": "overview_company",
        "text": "Reliance Industries Limited (RIL) is India's largest private sector company by revenue and market capitalization. Founded by Dhirubhai Ambani in 1966, the company is headquartered in Mumbai, Maharashtra. RIL operates across energy, petrochemicals, natural gas, retail, telecommunications, and digital services. The company is listed on BSE and NSE. As of FY2023, RIL employs over 2,36,334 employees across its businesses. Chairman and Managing Director is Mukesh D. Ambani.",
        "metadata": {"category": "overview", "section": "company_profile", "year": "2023"}
    },
    {
        "id": "overview_businesses",
        "text": "Reliance Industries operates through five major business segments: (1) Oil to Chemicals (O2C) — includes refining, petrochemicals and fuels; (2) Oil and Gas Exploration & Production (E&P); (3) Retail — Reliance Retail is India's largest retailer; (4) Digital Services — Jio Platforms offering telecom and digital services; (5) Financial Services — Jio Financial Services. The company follows a strategy of vertical integration and consumer-facing businesses.",
        "metadata": {"category": "overview", "section": "business_segments", "year": "2023"}
    },

    # ── Financial Performance ──
    {
        "id": "finance_revenue",
        "text": "Reliance Industries FY2023 Financial Highlights: Total Revenue from Operations was Rs 9,74,864 crore (approximately $118 billion), a 23.9% increase from Rs 7,86,820 crore in FY2022. EBITDA (Earnings Before Interest, Taxes, Depreciation and Amortization) stood at Rs 1,53,920 crore, up 22.7% year-on-year. Net Profit after tax was Rs 73,670 crore, an increase of 11.3% compared to FY2022. The company crossed the Rs 1 lakh crore EBITDA milestone for the first time.",
        "metadata": {"category": "financials", "section": "revenue", "year": "2023"}
    },
    {
        "id": "finance_profit",
        "text": "Reliance Industries Profit Analysis FY2023: Net Profit (PAT) was Rs 73,670 crore compared to Rs 66,198 crore in FY2022, a growth of 11.3%. Basic Earnings Per Share (EPS) was Rs 109.03. Return on Equity (ROE) was 9.8%. Return on Capital Employed (ROCE) was 9.2%. The O2C segment contributed Rs 59,596 crore to EBITDA. Retail segment EBITDA was Rs 17,928 crore. Digital services (Jio) EBITDA was Rs 51,320 crore.",
        "metadata": {"category": "financials", "section": "profit", "year": "2023"}
    },
    {
        "id": "finance_balance_sheet",
        "text": "Reliance Industries Balance Sheet FY2023: Total Assets stood at Rs 17,96,025 crore. Total Equity was Rs 7,84,246 crore. Total Debt was Rs 3,30,376 crore. Net Debt (Debt minus Cash) was Rs 1,18,143 crore. Cash and Cash Equivalents were Rs 2,12,233 crore. Capital Expenditure for FY2023 was Rs 1,41,809 crore, primarily invested in new energy, retail expansion and 5G rollout. Debt-to-Equity ratio improved to 0.42x.",
        "metadata": {"category": "financials", "section": "balance_sheet", "year": "2023"}
    },
    {
        "id": "finance_segment_wise",
        "text": "Segment-wise Revenue FY2023: O2C (Oil to Chemicals) segment revenue was Rs 6,05,007 crore, contributing 62% of total revenue. Retail segment revenue was Rs 2,60,364 crore, growing 29.8% year-on-year, contributing 27% of revenue. Digital Services (Jio) revenue was Rs 97,580 crore, growing 17.9% year-on-year. Oil & Gas E&P revenue was Rs 19,227 crore. The retail and digital businesses now contribute over 50% of EBITDA, reflecting successful diversification.",
        "metadata": {"category": "financials", "section": "segment_revenue", "year": "2023"}
    },

    # ── Key Highlights ──
    {
        "id": "highlight_jio",
        "text": "Jio Platforms Key Highlights FY2023: Jio crossed 439.3 million subscribers, the largest telecom operator in India. 5G services were launched across 1,000+ cities in India. Average Revenue Per User (ARPU) improved to Rs 178.8 per month. Jio introduced JioAirFiber for home broadband. Jio Financial Services was demerged as a separate listed entity. Jio invested Rs 2 lakh crore in 5G infrastructure rollout across India.",
        "metadata": {"category": "highlights", "section": "jio", "year": "2023"}
    },
    {
        "id": "highlight_retail",
        "text": "Reliance Retail Key Highlights FY2023: Reliance Retail became the most profitable retailer in Asia. Total store count reached 18,040 stores across 7,000+ cities. Retail area expanded to 6.5 crore square feet. Registered customers crossed 24.9 crore. Fashion & Lifestyle, Grocery, Electronics and B2B Commerce are key verticals. JioMart digital commerce platform saw strong growth. Acquired several brands including Metro Cash & Carry India.",
        "metadata": {"category": "highlights", "section": "retail", "year": "2023"}
    },
    {
        "id": "highlight_new_energy",
        "text": "New Energy Business Highlights FY2023: Reliance announced a Rs 75,000 crore investment in New Energy over 3 years. Four Giga Factories being set up in Jamnagar for solar panels, hydrogen, fuel cells and grid batteries. Reliance aims to produce 100 GW of solar energy by 2030. Company acquired REC Solar Holdings for solar panel manufacturing. The new energy business is a key future growth driver targeting India's energy transition.",
        "metadata": {"category": "highlights", "section": "new_energy", "year": "2023"}
    },
    {
        "id": "highlight_o2c",
        "text": "Oil to Chemicals (O2C) Highlights FY2023: Jamnagar refinery processed 68.2 million tonnes of crude oil. Refinery throughput increased by 4.2% year-on-year. Exports of O2C products were Rs 2,27,834 crore. The segment benefits from one of the world's most complex refineries. Integration of petrochemicals with refining provides margin stability. Revenue from fuel retailing through Reliance BP petrol pumps also contributes to O2C.",
        "metadata": {"category": "highlights", "section": "o2c", "year": "2023"}
    },

    # ── Risk Factors ──
    {
        "id": "risk_crude_oil",
        "text": "Risk Factor — Crude Oil Price Volatility: Reliance's O2C segment is significantly impacted by global crude oil price fluctuations. A sharp rise in crude oil prices increases input costs, which may not be fully passed on to customers. Global geopolitical events, OPEC decisions, and demand-supply imbalances directly affect crude prices. The company mitigates this through hedging strategies, feedstock diversification, and high refinery complexity allowing processing of cheaper crude varieties.",
        "metadata": {"category": "risks", "section": "crude_oil_risk", "year": "2023"}
    },
    {
        "id": "risk_regulatory",
        "text": "Risk Factor — Regulatory and Policy Risk: Reliance operates in heavily regulated sectors including telecom, retail, and energy. Changes in government policies on spectrum allocation, FDI limits in retail, pricing of natural gas, and environmental regulations can impact operations and profitability. The company actively engages with regulators and maintains compliance teams. Telecom sector regulations by TRAI and petroleum pricing policies are key regulatory risks.",
        "metadata": {"category": "risks", "section": "regulatory_risk", "year": "2023"}
    },
    {
        "id": "risk_competition",
        "text": "Risk Factor — Competition Risk: In telecom, Jio faces competition from Airtel and Vi (Vodafone Idea). In retail, competition from Amazon, Flipkart, DMart, and local retailers is intense. In petrochemicals, global overcapacity and competition from Middle Eastern producers pose margin pressure. In new energy, competition from global solar manufacturers especially Chinese companies is significant. The company invests heavily in technology and scale to maintain competitive advantages.",
        "metadata": {"category": "risks", "section": "competition_risk", "year": "2023"}
    },
    {
        "id": "risk_debt",
        "text": "Risk Factor — Debt and Liquidity Risk: Reliance carries significant debt of Rs 3,30,376 crore. Large capital expenditure commitments in 5G, new energy, and retail expansion increase debt levels. Rising interest rates globally increase borrowing costs. However, the company maintains strong cash flows of Rs 2,12,233 crore and has access to international capital markets. Credit ratings are investment grade from major agencies. Net debt to EBITDA ratio stands at 0.77x which is manageable.",
        "metadata": {"category": "risks", "section": "debt_risk", "year": "2023"}
    },
    {
        "id": "risk_cyber",
        "text": "Risk Factor — Cybersecurity and Data Privacy Risk: As a large digital services provider through Jio with 439 million subscribers, Reliance faces significant cybersecurity risks. Data breaches, ransomware attacks, and system outages can cause financial and reputational damage. With increasing digital transactions on JioMart and Reliance Retail platforms, data privacy risks under India's Personal Data Protection framework are significant. The company invests in cybersecurity infrastructure and follows international security standards.",
        "metadata": {"category": "risks", "section": "cyber_risk", "year": "2023"}
    },

    # ── Future Outlook ──
    {
        "id": "outlook_strategy",
        "text": "Future Strategy and Outlook: Reliance's growth strategy focuses on three pillars: (1) New Energy — Rs 75,000 crore investment to become a global green energy leader; (2) New Commerce — expanding Reliance Retail and JioMart to every corner of India; (3) New Technology — leveraging Jio's 5G network for digital services, AI, and cloud computing. The company aims to double its EBITDA in 5 years. Succession planning with Mukesh Ambani's children Isha, Akash, and Anant taking leadership roles is underway.",
        "metadata": {"category": "outlook", "section": "strategy", "year": "2023"}
    },
    {
        "id": "outlook_dividends",
        "text": "Dividend and Shareholder Returns FY2023: Reliance declared a dividend of Rs 9 per share for FY2023, same as FY2022. Total dividend payout was Rs 6,084 crore. The company has consistently paid dividends since listing. Market capitalization as of March 2023 was approximately Rs 16.8 lakh crore, making it the most valuable Indian company. The company also completed buybacks in previous years to return value to shareholders.",
        "metadata": {"category": "outlook", "section": "dividends", "year": "2023"}
    },
]
