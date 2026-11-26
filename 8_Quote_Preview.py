import streamlit as st
from datetime import date
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, HRFlowable
from reportlab.lib.enums import TA_CENTER
import os
import io

st.set_page_config(page_title="Quote Preview – Doughty Estimates", layout="wide")

COMPANY = {
    "name": "R Doughty Construction Ltd",
    "address": "9 Goodwick Drive, Wrexham, LL13 0JY",
    "phone": "07894076066",
    "email": "info@rdoughtyconstruction.co.uk",
    "web": "rdoughtyconstruction.co.uk",
    "company_no": "15404956",
    "vat_no": "472159385",
}

if "current_job" not in st.session_state or st.session_state.current_job is None:
    st.warning("No job selected. Create or open a job first.")
    st.stop()

job = st.session_state.current_job

st.title("Quote Preview")
st.caption("Professional quote ready for the customer")

# Header
st.markdown(f"""
### {COMPANY['name']}
{COMPANY['address']}  
Tel: {COMPANY['phone']} | Email: {COMPANY['email']} | Web: {COMPANY['web']}  
Company No: {COMPANY['company_no']} | VAT: {COMPANY['vat_no']}
""")

st.markdown("---")
st.markdown("## QUOTATION")

c1, c2 = st.columns(2)
with c1:
    st.write(f"**Quote Ref:** {job.get('id', 'DE/XXXX')}")
    st.write(f"**Date:** {date.today().strftime('%d/%m/%Y')}")
    st.write(f"**Valid for:** 30 days")
with c2:
    st.write(f"**Client:** {job.get('client', '–')}")
    st.write(f"**Site:** {job.get('address', '–')}")
    st.write(f"**Job:** {job.get('name', '–')}")

st.markdown("---")
st.subheader("Description of Works")

construction_net = (job.get("quote_net", 0) or 0) - (job.get("plumber_price", 0) or 0) - (job.get("electrician_price", 0) or 0)
if construction_net < 0:
    construction_net = job.get("quote_net", 0) or 0

st.write("**1. Construction works** as detailed in the drawings and specification")
st.write(f"Net: £{construction_net:,.2f}")

plumber = job.get("plumber_price", 0) or 0
if plumber > 0:
    st.write(f"**2. Plumbing works** (as quoted by plumber – {job.get('plumber_ref', 'see attached')})")
    st.write(f"Net: £{plumber:,.2f}")

electrician = job.get("electrician_price", 0) or 0
if electrician > 0:
    st.write(f"**3. Electrical works** (as quoted by electrician – {job.get('electrician_ref', 'see attached')})")
    st.write(f"Net: £{electrician:,.2f}")

st.markdown("---")

net = job.get("quote_net", 0) or 0
vat = job.get("quote_vat", 0) or 0
total = job.get("quote_total", 0) or 0

c1, c2, c3 = st.columns(3)
c1.metric("Net Total", f"£{net:,.2f}")
c2.metric("VAT 20%", f"£{vat:,.2f}")
c3.metric("Total (Inc VAT)", f"£{total:,.2f}")

st.markdown("---")
st.subheader("Payment Plan")
st.caption("By accepting this quotation you also accept the payment plan below.")

stages = job.get("payment_stages", [])
if stages and net > 0:
    import pandas as pd
    rows = []
    for s in stages:
        pct = s.get("pct", 0)
        net_amt = net * (pct / 100)
        vat_amt = net_amt * 0.20
        rows.append({
            "Stage": s.get("name", ""),
            "%": f"{pct}%",
            "Net £": f"£{net_amt:,.2f}",
            "VAT £": f"£{vat_amt:,.2f}",
            "Total Inc VAT £": f"£{net_amt + vat_amt:,.2f}",
        })
    st.table(pd.DataFrame(rows))
else:
    st.info("Set the payment plan percentages on the Quote page first.")

st.markdown("---")
st.subheader("Exclusions")
st.write("""
- Any works not specifically described above  
- Kitchen units, sanitaryware, flooring finishes and decoration unless stated  
- Client-supplied items or works by others  
""")

st.markdown("---")
st.subheader("Acceptance")
st.write("""
I / We accept this quotation **and the payment plan** shown above and authorise R Doughty Construction Ltd to proceed with the works.
""")

st.text_input("Signed")
st.text_input("Print Name")
st.text_input("Date")

st.markdown("---")
st.caption(f"{COMPANY['name']} | {COMPANY['address']} | {COMPANY['phone']} | {COMPANY['email']} | {COMPANY['web']}")

# ---------- PDF GENERATION ----------
def generate_pdf(job, company):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=15*mm, leftMargin=15*mm, topMargin=12*mm, bottomMargin=12*mm)
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name='CompanyDetail', fontName='Helvetica', fontSize=8, textColor=HexColor('#555555')))
    styles.add(ParagraphStyle(name='QuoteTitle', fontName='Helvetica-Bold', fontSize=14, textColor=white, alignment=TA_CENTER))
    styles.add(ParagraphStyle(name='SectionHead', fontName='Helvetica-Bold', fontSize=11, textColor=HexColor('#1F4E79')))
    styles.add(ParagraphStyle(name='BodyText2', fontName='Helvetica', fontSize=9))
    styles.add(ParagraphStyle(name='Small', fontName='Helvetica', fontSize=8, textColor=HexColor('#666666')))

    story = []
    PRIMARY = HexColor('#1F4E79')

    logo_path = Path(__file__).parent.parent.parent / "logo_for_quote.png"
    if logo_path.exists():
        logo = Image(str(logo_path), width=28*mm, height=28*mm)
        header_data = [[logo, Paragraph(
            f"<b>{company['name'].upper()}</b><br/>"
            f"{company['address']}<br/>"
            f"Tel: {company['phone']} | Email: {company['email']}<br/>"
            f"Web: {company['web']}<br/>"
            f"Company No: {company['company_no']} | VAT: {company['vat_no']}",
            styles['CompanyDetail']
        )]]
        header_table = Table(header_data, colWidths=[35*mm, 145*mm])
        header_table.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'MIDDLE'), ('LEFTPADDING', (0, 0), (-1, -1), 0)]))
        story.append(header_table)
    else:
        story.append(Paragraph(f"<b>{company['name'].upper()}</b>", styles['SectionHead']))

    story.append(Spacer(1, 4*mm))
    banner = Table([[Paragraph("QUOTATION", styles['QuoteTitle'])]], colWidths=[180*mm])
    banner.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), PRIMARY), ('ALIGN', (0, 0), (-1, -1), 'CENTER'), ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6)]))
    story.append(banner)
    story.append(Spacer(1, 5*mm))

    # Meta
    meta = [
        [Paragraph(f"<b>Quote Ref:</b> {job.get('id', 'DE/XXXX')}", styles['BodyText2']),
         Paragraph(f"<b>Client:</b> {job.get('client', '–')}", styles['BodyText2'])],
        [Paragraph(f"<b>Date:</b> {date.today().strftime('%d/%m/%Y')}", styles['BodyText2']),
         Paragraph(f"<b>Site:</b> {job.get('address', '–')}", styles['BodyText2'])],
        [Paragraph("<b>Valid for:</b> 30 days", styles['BodyText2']),
         Paragraph(f"<b>Job:</b> {job.get('name', '–')}", styles['BodyText2'])],
    ]
    meta_table = Table(meta, colWidths=[90*mm, 90*mm])
    story.append(meta_table)
    story.append(Spacer(1, 4*mm))
    story.append(HRFlowable(width="100%", thickness=1, color=PRIMARY))

    story.append(Paragraph("DESCRIPTION OF WORKS", styles['SectionHead']))

    works = [
        [Paragraph("<b>No.</b>", styles['BodyText2']), Paragraph("<b>Description</b>", styles['BodyText2']), Paragraph("<b>Net £</b>", styles['BodyText2'])],
        ["1", Paragraph("Construction works as detailed in the drawings and specification", styles['BodyText2']), f"£{construction_net:,.2f}"],
    ]
    if plumber > 0:
        works.append(["2", Paragraph(f"Plumbing works ({job.get('plumber_ref', 'as quoted')})", styles['BodyText2']), f"£{plumber:,.2f}"])
    if electrician > 0:
        works.append(["3", Paragraph(f"Electrical works ({job.get('electrician_ref', 'as quoted')})", styles['BodyText2']), f"£{electrician:,.2f}"])

    works_table = Table(works, colWidths=[12*mm, 130*mm, 38*mm])
    works_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#E8F0F7')),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#CCCCCC')),
        ('ALIGN', (2, 0), (2, -1), 'RIGHT'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(works_table)
    story.append(Spacer(1, 4*mm))

    totals = [
        ["Subtotal (Net)", f"£{net:,.2f}"],
        ["VAT 20%", f"£{vat:,.2f}"],
        ["TOTAL (Inc VAT)", f"£{total:,.2f}"],
    ]
    totals_table = Table(totals, colWidths=[140*mm, 40*mm])
    totals_table.setStyle(TableStyle([
        ('FONTNAME', (0, 2), (-1, 2), 'Helvetica-Bold'),
        ('BACKGROUND', (0, 2), (-1, 2), PRIMARY),
        ('TEXTCOLOR', (0, 2), (-1, 2), white),
        ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
        ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#CCCCCC')),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(totals_table)

    if stages and net > 0:
        story.append(Paragraph("PAYMENT PLAN", styles['SectionHead']))
        story.append(Paragraph("By accepting this quotation you also accept the payment plan below.", styles['Small']))
        story.append(Spacer(1, 2*mm))
        plan = [[Paragraph("<b>Stage</b>", styles['BodyText2']), Paragraph("<b>%</b>", styles['BodyText2']),
                 Paragraph("<b>Net £</b>", styles['BodyText2']), Paragraph("<b>VAT £</b>", styles['BodyText2']),
                 Paragraph("<b>Total Inc VAT</b>", styles['BodyText2'])]]
        for s in stages:
            pct = s.get("pct", 0)
            n = net * (pct / 100)
            v = n * 0.20
            plan.append([s.get("name", ""), f"{pct}%", f"£{n:,.2f}", f"£{v:,.2f}", f"£{n+v:,.2f}"])
        plan_table = Table(plan, colWidths=[50*mm, 20*mm, 35*mm, 35*mm, 40*mm])
        plan_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), PRIMARY),
            ('TEXTCOLOR', (0, 0), (-1, 0), white),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('ALIGN', (1, 0), (-1, -1), 'RIGHT'),
            ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#CCCCCC')),
            ('TOPPADDING', (0, 0), (-1, -1), 4),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ]))
        story.append(plan_table)

    story.append(Paragraph("EXCLUSIONS", styles['SectionHead']))
    story.append(Paragraph("• Any works not specifically described above<br/>• Kitchen units, sanitaryware, flooring finishes and decoration unless stated<br/>• Client-supplied items or works by others", styles['BodyText2']))

    story.append(Paragraph("ACCEPTANCE", styles['SectionHead']))
    story.append(Paragraph("I / We accept this quotation <b>and the payment plan</b> shown above and authorise R Doughty Construction Ltd to proceed with the works.", styles['BodyText2']))
    story.append(Spacer(1, 6*mm))
    story.append(Paragraph("Signed: ________________________     Print Name: ________________________     Date: ____________", styles['BodyText2']))

    story.append(Spacer(1, 8*mm))
    story.append(HRFlowable(width="100%", thickness=0.5, color=HexColor('#AAAAAA')))
    story.append(Paragraph(f"{company['name']} | {company['address']} | {company['phone']} | {company['email']} | {company['web']}", styles['Small']))

    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()

# Download button
pdf_bytes = generate_pdf(job, COMPANY)
st.download_button(
    label="Download Professional PDF Quote",
    data=pdf_bytes,
    file_name=f"Quote_{job.get('id', 'job')}_{date.today().strftime('%Y%m%d')}.pdf",
    mime="application/pdf",
    type="primary",
    use_container_width=True
)

st.markdown("---")
c1, c2 = st.columns(2)
with c1:
    if st.button("← Back to Quote"):
        st.switch_page("pages/5_Quote.py")
with c2:
    if st.button("← Home"):
        st.switch_page("Home.py")
