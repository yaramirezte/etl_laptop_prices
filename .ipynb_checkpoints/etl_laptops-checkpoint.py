import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import os

# Paso 1: EXTRAER
def extract_data():
    url = "https://books.toscrape.com/"
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    response = requests.get(url, headers=headers)
    response.encoding = 'utf-8'
    
    if response.status_code != 200:
        print(f"Error al acceder a la página: {response.status_code}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    products = soup.select("article.product_pod")

    data = []
    for product in products:
        title = product.h3.a["title"]
        price = product.select_one(".price_color").text.replace("£", "").strip()
        rating_class = product.p.get("class")
        rating = rating_class[1] if len(rating_class) > 1 else "No rating"
        data.append({
            "title": title,
            "price": float(price),
            "rating": rating,
            "scraped_at": datetime.now().isoformat()
        })

    return data

# Paso 2: TRANSFORMAR
def transform_data(data):
    df = pd.DataFrame(data)
    rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
    df["rating"] = df["rating"].map(rating_map).fillna(0)
    return df

# Paso 3: CARGAR
def load_data(df, output_path="data/laptops_raw.csv"):
    os.makedirs("data", exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"✅ Datos guardados en: {output_path}")

# MAIN
if __name__ == "__main__":
    print("🚀 Ejecutando ETL...")
    raw_data = extract_data()
    if raw_data:
        df = transform_data(raw_data)
        load_data(df)
    else:
        print("⚠️ No se extrajeron datos.")