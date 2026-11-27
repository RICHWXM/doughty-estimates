# Deploying Doughty Estimates

## Option 1 – Streamlit Community Cloud (Recommended to start)

1. Create a free account at https://share.streamlit.io
2. Connect your GitHub account (or upload the app folder)
3. Set the main file to: `app/Home.py`
4. Deploy
5. You will receive a private link you can open on your phone or laptop

## Option 2 – Run locally (if you later install Python)

```bash
cd app
pip install -r requirements.txt
streamlit run Home.py
```

## What is included in this build

- Login screen
- Home dashboard
- Job creation & list
- Editable rates
- Takeoff (rooms + openings)
- Materials list
- Merchant contacts
- Quote engine with:
  - Labour rates
  - Plumber & Electrician prices
  - Payment plan by percentages
  - Automatic VAT
- Quote preview
- Branded PDF quote capability
- Company branding (R Doughty Construction Ltd)

## Company details locked in

R Doughty Construction Ltd  
9 Goodwick Drive, Wrexham, LL13 0JY  
07894076066  
info@rdoughtyconstruction.co.uk  
rdoughtyconstruction.co.uk  
Company No: 15404956  
VAT: 472159385

## Next after first deploy

- Test with South Col job
- Add real PDF download button
- Activate full login
- Add customer Accept/Decline link
- Connect merchant email sending
