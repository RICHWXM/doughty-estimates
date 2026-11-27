# Doughty Estimates

**R Doughty Construction Ltd**  
9 Goodwick Drive, Wrexham, LL13 0JY  
07894076066 | info@rdoughtyconstruction.co.uk | rdoughtyconstruction.co.uk  
Company No: 15404956 | VAT: 472159385

---

## Phase 1 – Core Pricing System

### What is included so far

- Home dashboard
- Create and edit jobs
- Jobs list
- Editable labour & trade rates
- Takeoff (Rooms in mm + Openings)
- Material list generation (CSV download)
- Merchant contacts (add and save)
- Quote engine with:
  - Your rates
  - Plumber price + reference
  - Electrician price + reference
  - Payment plan by percentages (auto £ + VAT)
- Branded quote template with company logo

### How to run (when hosted / on a machine with Python)

```bash
cd app
pip install -r ../requirements.txt
streamlit run Home.py
```

### Folder structure

```
doughty_estimates_full/
├── app/
│   ├── Home.py
│   └── pages/
│       ├── 1_Job_Details.py
│       ├── 2_Jobs_List.py
│       ├── 3_Rates.py
│       ├── 4_Takeoff.py
│       ├── 5_Quote.py
│       ├── 6_Materials.py
│       └── 7_Merchants.py
├── data/                  # Jobs, rates, merchants saved here
├── Doughty_Estimates_Branded_Quote_Template.xlsx
├── Doughty_Estimates_Product_Spec.md
└── requirements.txt
```

### Next to be built

- Professional PDF quote generation with logo
- Customer Accept / Decline link
- Basic login
- Send material list to merchants by email
- Full online hosting so it works on your phone

---

R Doughty Construction Ltd
