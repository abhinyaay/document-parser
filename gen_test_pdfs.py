from reportlab.pdfgen import canvas
import os

def create_pdf(filename, content):
    c = canvas.Canvas(filename)
    c.drawString(100, 750, content)
    c.save()

input_dir = "input"
if not os.path.exists(input_dir):
    os.makedirs(input_dir)

# 1. Corporation (SOI)
create_pdf(f"{input_dir}/soi_form.pdf", "This is a California Statement of Information filing for Acme Corp.")

# 2. IFTA
create_pdf(f"{input_dir}/ifta_report.pdf", "International Fuel Tax Agreement (IFTA) Quarterly Report.")

# 3. Drug Test
create_pdf(f"{input_dir}/drug_screen.pdf", "Department of Transportation (DOT) Drug and Alcohol Testing Results.")

# 4. Invoices
create_pdf(f"{input_dir}/invoice_101.pdf", "Invoice #101. Amount Due: $500. For Logistics Services.")

# 5. Unsure / Mixed (Should go to Manual_Verification)
create_pdf(f"{input_dir}/random_note.pdf", "Just a random sticky note scan with no context.")

print("Created 5 test PDFs.")
