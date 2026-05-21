import pandas as pd
import os

# Get the directory of the script
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, 'output', 'leads.csv')
output_path = os.path.join(script_dir, '..', 'docs', 'leads.md')

df = pd.read_csv(csv_path)

leads = []

for _, row in df.iterrows():
    title = row.get('title', '')
    phone = row.get('phone', '')
    website = row.get('website', '')
    email = row.get('emails', '')
    address = row.get('address', '')
    review_rating = row.get('review_rating', 0)
    review_count = row.get('review_count', 0)
    link = row.get('link', '')
    
    leads.append({
        'title': title,
        'phone': phone,
        'website': website,
        'email': email,
        'address': address,
        'review_rating': review_rating,
        'review_count': review_count,
        'link': link
    })

no_website = [l for l in leads if pd.isna(l['website']) or str(l['website']).strip() == '']
with_website = [l for l in leads if l not in no_website]

no_website_sorted = sorted(no_website, key=lambda x: x['review_rating'], reverse=True)
with_website_sorted = sorted(with_website, key=lambda x: x['review_rating'] * 1000 + x['review_count'], reverse=True)

md_content = """# Leads - Estudios Contables CABA

> Scraped: 19/04/2026 | Query: "Estudios contables en Ciudad Autonoma de Buenos Aires"

---

## 🔥 PRIORITARIOS - Sin Website

"""

for i, l in enumerate(no_website_sorted, 1):
    md_content += f"""
### {i}. {l['title']}
- **Teléfono:** {l['phone'] if l['phone'] else '(no encontrado)'}
- **Email:** {l['email'] if l['email'] and pd.notna(l['email']) else '(no encontrado)'}
- **Website:** ❌ No tiene
- **Dirección:** {l['address']}
- **Rating:** ⭐ {l['review_rating']} ({int(l['review_count'])} reseñas)
- **Google Maps:** [Ver]({l['link']})

"""

md_content += """
---

## ⭐ CON BUENA REPUTACIÓN - Con Website

"""

for i, l in enumerate(with_website_sorted[:30], 1):
    md_content += f"""
### {i}. {l['title']}
- **Teléfono:** {l['phone'] if l['phone'] else '(no encontrado)'}
- **Email:** {l['email'] if l['email'] and pd.notna(l['email']) else '(no encontrado)'}
- **Website:** {l['website'] if l['website'] else '(no encontrado)'}
- **Dirección:** {l['address']}
- **Rating:** ⭐ {l['review_rating']} ({int(l['review_count'])} reseñas)
- **Google Maps:** [Ver]({l['link']})

"""

md_content += """
---

## 📋 TODOS LOS RESULTADOS

"""

for i, l in enumerate(leads, 1):
    has_web = bool(l['website']) and pd.notna(l['website']) and str(l['website']).strip() != ''
    web_status = "✅" if has_web else "❌"
    md_content += f"""
### {i}. {l['title']}
- **Teléfono:** {l['phone'] if l['phone'] else '(no encontrado)'}
- **Email:** {l['email'] if l['email'] and pd.notna(l['email']) else '(no encontrado)'}
- **Website:** {l['website'] if has_web else '(no encontrar)'} {web_status}
- **Dirección:** {l['address']}
- **Rating:** ⭐ {l['review_rating']} ({int(l['review_count'])} reseñas)
"""

email_count = sum(1 for l in leads if l['email'] and pd.notna(l['email']))
avg_rating = sum(l['review_rating'] for l in leads)/len(leads) if leads else 0

md_content += f"""
---

## 📊 Resumen

| Métrica | Valor |
|---------|-------|
| Total estudios encontrados | {len(leads)} |
| **Sin website (PRIORITARIOS)** | **{len(no_website)}** |
| Con website | {len(with_website)} |
| Con email | {email_count} |
| Rating promedio | {avg_rating:.1f} |

---

*Generated with Google Maps Scraper*
"""

with open(output_path, 'w', encoding='utf-8') as f:
    f.write(md_content)

print(f"Generated leads.md with {len(leads)} leads")
print(f"Without website: {len(no_website)}")
print(f"With website: {len(with_website)}")