import os
import pandas as pd
from datetime import datetime

DATA_DIR = "data"
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, "cleaned_data")
ENRICHED_DIR = os.path.join(DATA_DIR, "enriched_data")

os.makedirs(ENRICHED_DIR, exist_ok=True)

def enrich_data(date: datetime):
    # Charger les données transformées
    orders_path = os.path.join(PROCESSED_DATA_DIR, f"orders/{date.year}/{date.month}/{date.day}.csv")
    products_path = os.path.join(PROCESSED_DATA_DIR, f"products/{date.year}/{date.month}/{date.day}.csv")
    clients_path = os.path.join(PROCESSED_DATA_DIR, f"clients/{date.year}/{date.month}/{date.day}.csv")

    orders = pd.read_csv(orders_path)
    products = pd.read_csv(products_path)
    clients = pd.read_csv(clients_path)

    print("==== Données brutes chargées ====")
    print("Orders :\n", orders.head())
    print("Products :\n", products.head())
    print("Clients :\n", clients.head())

    #Stock disponible (ajout via merge sur product_id)
    stock_df = products[["product_id", "stock"]]
    orders = orders.merge(stock_df, on="product_id", how="left")
    print("\n==== Orders avec stock ====")
    print(orders.head())

    #Nombre de clients par jour
    daily_clients = orders.groupby("order_date")["customer_id"].nunique().reset_index(name="nb_clients")
    orders = orders.merge(daily_clients, on="order_date", how="left")
    print("\n==== Orders avec nb_clients ====")
    print(orders.head())

    #Chiffre d’affaires (CA = quantité * prix)
    orders["revenue"] = orders["quantity"] * orders["price"]
    print("\n==== Orders avec revenu calculé ====")
    print(orders[["order_id", "customer_id", "quantity", "price", "revenue"]].head())

    #CA mensuel
    orders["year_month"] = pd.to_datetime(orders["order_date"]).dt.to_period("M")
    monthly_revenue = orders.groupby("year_month")["revenue"].sum().reset_index()
    monthly_revenue.rename(columns={"revenue": "monthly_revenue"}, inplace=True)
    orders = orders.merge(monthly_revenue, on="year_month", how="left")
    print("\n==== Orders avec CA mensuel ====")
    print(orders.head())

    #Nombre de commandes par client
    orders_per_client = orders.groupby("customer_id")["order_id"].count().reset_index(name="nb_orders")
    orders = orders.merge(orders_per_client, on="customer_id", how="left")
    print("\n==== Orders avec nb_orders ====")
    print(orders.head())

    #Montant total dépensé par client
    spent_per_client = orders.groupby("customer_id")["revenue"].sum().reset_index(name="total_spent")
    orders = orders.merge(spent_per_client, on="customer_id", how="left")
    print("\n==== Orders avec total_spent ====")
    print(orders.head())

    # Sauvegarde des données enrichies
   # enriched_path = os.path.join(ENRICHED_DIR, f"enriched_{date.strftime('%Y-%m-%d')}.csv")
    #orders.to_csv(enriched_path, index=False)
   # print(f"\n✅ Données enrichies sauvegardées dans {enriched_path}")


if __name__ == "__main__":
    enrich_data(datetime.strptime("2024-05-2", "%Y-%m-%d"))
