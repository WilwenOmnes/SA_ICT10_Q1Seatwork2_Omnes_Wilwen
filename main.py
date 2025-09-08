from js import document

# Massage Services / String
business_name = "MasterMasseuse"
owner_name = "Wilwen Benedict P. Omnes"

# Integers
year_since = 2025

# Float
tax_rate = 0.08

# Boolean
offers_home_service = True

extra_services = ["Aromatherapy", "Hot Stones", "Foot Scrub"]
discount_days = ["Wednesday", "Friday"]

services = {
    "30-min Relaxation Massage": 300.00,
    "60-min Deep Tissue Massage": 600.00,
    "90-min Full Body Massage": 900.00,
    "Foot Massage": 250.00,
    "Head & Shoulder Massage": 200.00
}

business_hours = ("9:00 AM", "9:00 PM")

# Helper to write to an element
def write_el(id, content):
    el = document.getElementById(id)
    if el is not None:
        el.innerHTML = content

# Header info
write_el("name1", business_name)
write_el("owner", f"Owner: {owner_name}")
write_el("since", f"Since {year_since}")
write_el("heading1", "Massage Services Pricelist")
write_el("sinceFooter", str(year_since))
write_el("nameFooter", business_name)

# Table rows
table_html = ""
for service, price in services.items():
    table_html += f"<tr><td>{service}</td><td>₱{price:.2f}</td></tr>"
write_el("serviceTable", table_html)

# Additional info
write_el("openingHours", f"Open: {business_hours[0]} - {business_hours[1]}")
write_el("homeService", "Home Service Available" if offers_home_service else "No Home Service")

# Extra services
extra_html = "<ul>"
for s in extra_services:
    extra_html += f"<li>{s}</li>"
extra_html += "</ul>"
write_el("extraServices", extra_html)

# Discount days
discount_html = "<ul>"
for d in discount_days:
    discount_html += f"<li>{d}</li>"
discount_html += "</ul>"
write_el("discountDays", discount_html)

# Tax
write_el("taxRate", f"Tax Rate: {tax_rate*100:.0f}%")
