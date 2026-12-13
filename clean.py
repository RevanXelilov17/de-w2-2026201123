import unicodedata
import pandas as pd

ID = "2026201123"
log = []

def qeyd(addim, evvel, sonra, tesir, sebeb):
    log.append([addim, evvel, sonra, tesir, sebeb])
    pd.DataFrame(log, columns=["addim", "evvel_setir", "sonra_setir",
        "tesir_eden_setir", "sebeb"]).to_csv("cleaning_log.csv", index=False, encoding="utf-8-sig")
    print(f"{addim}: {evvel} -> {sonra} (tesir: {tesir})")

orders = pd.read_csv(f"orders_{ID}.csv")
customers = pd.read_json(f"customers_{ID}.jsonl", lines=True)
print("Baslangic:", len(orders), "sifaris,", len(customers), "musteri")

# 1. Unikalliq
n = len(orders)
orders = orders.drop_duplicates()
qeyd("unikalliq_sifaris", n, len(orders), n - len(orders), "Tam tekrar setirler geliri iki defe sayir")

# 2. Tamliq
n = len(orders)
orders["amount"] = pd.to_numeric(orders["amount"], errors="coerce")
orders = orders.dropna(subset=["amount"])
qeyd("tamliq_amount", n, len(orders), n - len(orders), "N/A meblegi texmin etmek uydurma gelir yaradar")

# 3. Duzgunluk
n = len(orders)
orders = orders[orders["amount"] > 0]
qeyd("duzgunluk_menfi", n, len(orders), n - len(orders), "Sifaris meblegi menfi ola bilmez")

# 4. Vaxtinda olma
SON_TARIX = "2026-12-31"
n = len(orders)
orders["order_date"] = pd.to_datetime(orders["order_date"], format="%d.%m.%Y")
orders = orders[orders["order_date"] <= SON_TARIX]
qeyd("vaxtinda_olma", n, len(orders), n - len(orders), "Data 2026-ci ile aiddir, 2027 tarixi sehvdir")
print("13.12.2026-dan sonraki setir:", (orders["order_date"] > "2026-12-13").sum())
