import pandas as pd
import os
import urllib.parse

script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, 'output', 'leads.csv')
output_dir = os.path.join(script_dir, '..', 'docs', 'contactos')

df = pd.read_csv(csv_path)

mensaje = """Hola, como estan? Los encontre en Google Maps y queria escribirles brevemente.

Soy Nicolas, desarrollador de software. Me especializo en sitios para estudios contables y profesionales independientes, sitios que generan confianza, aparecen bien en Google y convierten visitas en consultas.

Vi que no cuentan con pagina web propia, y creo que podria ser una buena oportunidad para el estudio.

Si les interesa charlamos, y si ven que encaja les paso una demo de como quedaria."""

no_website = df[df['website'].isna() | (df['website'].astype(str).str.strip() == '')]

for idx, row in no_website.iterrows():
    title = str(row['title'])[:50]
    title_clean = "".join(c for c in title if c.isalnum() or c == ' ').strip().replace(' ', '_')
    phone = str(row['phone']) if pd.notna(row['phone']) else ''
    
    if phone and phone != 'nan':
        phone_clean = ''.join(c for c in phone if c.isdigit() or c == '+')
        # Agregar prefijo argentino si no está
        if not phone_clean.startswith('549') and not phone_clean.startswith('54'):
            phone_clean = '549' + phone_clean.lstrip('0')
        
        wa_link = f"https://wa.me/{phone_clean}?text={urllib.parse.quote(mensaje)}"
        wa_link_encoded = f"https://wa.me/{phone_clean}?text={urllib.parse.quote(mensaje)}"
        
        filename = os.path.join(output_dir, f"{title_clean}.md")
        
        content = f"""# {row['title']}

## Datos de Contacto

- **Teléfono:** {phone}
- **Dirección:** {row['address']}
- **Rating:** ⭐ {row['review_rating']} ({int(row['review_count'])} reseñas)
- **Google Maps:** [Ver]({row['link']})

## WhatsApp

[Enviar mensaje]({wa_link})

O copiá este link:
```
{wa_link_encoded}
```

## Mensaje

```
{mensaje}
```
"""
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)

print(f"Generados {len(no_website)} archivos de contacto en {output_dir}")