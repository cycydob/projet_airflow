import os
import pandas as pd
from datetime import datetime

DATA_DIR = "data"
RAW_DATA_DIR = os.path.join(DATA_DIR, "raw_data")
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, "cleaned_data")

def transform_clients(date: datetime):
    input_path = os.path.join(RAW_DATA_DIR, f"clients/{date.year}/{date.month}/{date.day}.csv")
    if not os.path.exists(input_path):
        print(f"Fichier clients non trouvé : {input_path}")
        return
    df = pd.read_csv(input_path)
    # Nettoyage : suppression doublons, valeurs manquantes, emails invalides
    df = df.drop_duplicates(subset=["customer_id"])
    df = df[df["email"].str.contains("@")]
    df = df.dropna(subset=["customer_id", "firstname", "lastname", "email"])
    # Sauvegarde
    output_dir = os.path.join(PROCESSED_DATA_DIR, f"clients/{date.year}/{date.month}")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, f"{date.day}.csv")
    df.to_csv(output_path, index=False)
    print(f"Clients transformés sauvegardés dans : {output_path}")

def transform_products(date: datetime):
    input_path = os.path.join(RAW_DATA_DIR, f"products/{date.year}/{date.month}/{date.day}.csv")
    if not os.path.exists(input_path):
        print(f"Fichier produits non trouvé : {input_path}")
        return
    df = pd.read_csv(input_path)
    # Nettoyage : suppression doublons, valeurs manquantes, conversion stock
    df = df.drop_duplicates(subset=["product_id"])
    df = df.dropna(subset=["product_id", "stock"])
    df["stock"] = df["stock"].fillna(0).astype(int)
    # Sauvegarde
    output_dir = os.path.join(PROCESSED_DATA_DIR, f"products/{date.year}/{date.month}")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, f"{date.day}.csv")
    df.to_csv(output_path, index=False)
    print(f"Produits transformés sauvegardés dans : {output_path}")

def transform_orders(date: datetime):
    input_path = os.path.join(RAW_DATA_DIR, f"orders/{date.year}/{date.month}/{date.day}.csv")
    if not os.path.exists(input_path):
        print(f"Fichier commandes non trouvé : {input_path}")
        return
    df = pd.read_csv(input_path)
    # Nettoyage : suppression doublons, valeurs manquantes, conversion types, quantités > 0
    df = df.drop_duplicates(subset=["order_id"])
    df = df.dropna(subset=["order_id", "customer_id", "product_id", "quantity", "price"])
    df["quantity"] = df["quantity"].astype(int)
    df["price"] = df["price"].astype(float)
    df = df[df["quantity"] > 0]
    # Sauvegarde
    output_dir = os.path.join(PROCESSED_DATA_DIR, f"orders/{date.year}/{date.month}")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, f"{date.day}.csv")
    df.to_csv(output_path, index=False)
    print(f"Commandes transformées sauvegardées dans : {output_path}")

if __name__ == "__main__":
    date = datetime.strptime("2024-05-02", "%Y-%m-%d")
    transform_orders(date)
    transform_products(date)
    transform_clients(date)