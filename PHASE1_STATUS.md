# Doughty Estimates – Phase 1 Build Status

**Last updated:** 24 November 2026

## Company
R Doughty Construction Ltd  
9 Goodwick Drive, Wrexham, LL13 0JY  
07894076066 | info@rdoughtyconstruction.co.uk | rdoughtyconstruction.co.uk  
Company No: 15404956 | VAT: 472159385

---

## Completed in Phase 1

### Core App Pages
- [x] Home dashboard
- [x] Login screen (placeholder)
- [x] Job Details (create / edit)
- [x] Jobs List
- [x] Rates (fully editable)
- [x] Takeoff – Rooms (mm, solid floor flag, remove option, live totals)
- [x] Takeoff – Openings (with notes and remove)
- [x] Quote engine
- [x] Materials list + CSV download
- [x] Merchant contacts (add / edit / save)
- [x] Quote Preview (customer view layout)

### Quote Features
- [x] Construction + Plumbing + Electrical lines
- [x] Plumber price + reference
- [x] Electrician price + reference
- [x] Payment plan by percentages
- [x] Automatic £ calculation from %
- [x] Automatic VAT 20%
- [x] Branded Excel quote template with logo
- [x] Professional PDF quote with logo
- [x] Company details on all documents
- [x] Acceptance wording that includes payment plan

### Data
- [x] Rates saved
- [x] Jobs saved (JSON)
- [x] Merchants saved

### Design for future AI
- [x] Takeoff structure ready for AI-assisted measurement suggestions from drawings
- [x] Clear separation so new AI modules can be added later without rebuilding the core

---

## Still in progress / Next

- [x] Materials page improved (better downloads + clear next steps)
- [x] Upload Drawings page (store PDFs with the job + AI notes field)
- [ ] Customer Accept / Decline link (returns into app)
- [ ] Full secure login + multi-user
- [ ] Online hosting (phone + laptop)
- [ ] Email material list to merchants from app
- [ ] Email final quote to customer
- [ ] AI drawing-reading module (when ready)

---

## How the payment plan works (confirmed)

1. You enter percentage for each stage (must total 100%)
2. App calculates Net £ from the quote total
3. App adds VAT 20%
4. Customer sees clear table of stages with Net / VAT / Total
5. Accepting the quote also accepts the payment plan

---

## File locations

- App code: `app/`
- Branded quote template: `Doughty_Estimates_Branded_Quote_Template.xlsx`
- Sample PDF quote: `Doughty_Estimates_Sample_Quote.pdf`
- Product specification: `Doughty_Estimates_Product_Spec.md`
- Logo: `logo_for_quote.png`

---

**Current focus:** Offline polishing for accuracy and usability. Online deployment only when the core is solid.  
**AI readiness:** Structure is designed so the latest drawing-reading and measurement AI tools can be integrated later.

## Company
R Doughty Construction Ltd  
9 Goodwick Drive, Wrexham, LL13 0JY  
07894076066 | info@rdoughtyconstruction.co.uk | rdoughtyconstruction.co.uk  
Company No: 15404956 | VAT: 472159385

---

## Completed in Phase 1

### Core App Pages
- [x] Home dashboard
- [x] Login screen (placeholder)
- [x] Job Details (create / edit)
- [x] Jobs List
- [x] Rates (fully editable)
- [x] Takeoff – Rooms (mm, solid floor flag)
- [x] Takeoff – Openings
- [x] Quote engine
- [x] Materials list + CSV download
- [x] Merchant contacts (add / edit / save)
- [x] Quote Preview (customer view layout)

### Quote Features
- [x] Construction + Plumbing + Electrical lines
- [x] Plumber price + reference
- [x] Electrician price + reference
- [x] Payment plan by percentages
- [x] Automatic £ calculation from %
- [x] Automatic VAT 20%
- [x] Branded Excel quote template with logo
- [x] Company details on all documents
- [x] Acceptance wording that includes payment plan

### Data
- [x] Rates saved
- [x] Jobs saved (JSON)
- [x] Merchants saved

---

## Still in progress / Next

- [ ] Real PDF generation of branded quote
- [ ] Customer Accept / Decline link (returns into app)
- [ ] Full secure login + multi-user
- [ ] Online hosting (phone + laptop)
- [ ] Email material list to merchants from app
- [ ] Email final quote to customer

---

## How the payment plan works (confirmed)

1. You enter percentage for each stage (must total 100%)
2. App calculates Net £ from the quote total
3. App adds VAT 20%
4. Customer sees clear table of stages with Net / VAT / Total
5. Accepting the quote also accepts the payment plan

---

## File locations

- App code: `app/`
- Branded quote template: `Doughty_Estimates_Branded_Quote_Template.xlsx`
- Product specification: `Doughty_Estimates_Product_Spec.md`
- Logo: `logo_for_quote.png`

---

**Next build focus:** PDF quote generation + preparing for online deployment.
