"""Simulated online-retail transactions (Dec 2025 - Nov 2026) for an Indian e-commerce store.
Customers follow different life-cycles (loyal, one-off, churned...) and the raw file is
deliberately messy: mixed date formats, duplicates, returns, guest checkouts, typos, bad prices."""
import numpy as np, pandas as pd
rng = np.random.default_rng(11)
days = pd.date_range("2025-12-01", "2026-11-30"); nd = len(days)
w = np.ones(nd); w[(days >= "2026-10-20") & (days <= "2026-11-12")] = 2.2   # Diwali season
w[(days >= "2026-01-22") & (days <= "2026-01-27")] = 1.6                   # Republic Day sale
N = 3000
arch = rng.choice(["champion","loyal","new","atrisk","oneoff"], N, p=[.12,.23,.20,.20,.25])
cities = ["Delhi","Mumbai","Bengaluru","Chandigarh","Pune","Jaipur","Hyderabad","Lucknow"]
cp = [.2,.18,.17,.10,.12,.08,.10,.05]
cats = {"Groceries":(180,.5),"Electronics":(4500,.9),"Fashion":(1100,.6),"Home & Kitchen":(900,.7),
        "Beauty":(450,.5),"Books":(300,.4),"Sports":(1500,.7)}
cn = list(cats)
rows, inv = [], 500000
for c in range(N):
    a = arch[c]
    if a == "champion": j = rng.integers(0,120); l = nd-1-rng.integers(0,25); n = rng.integers(16,30)
    elif a == "loyal": j = rng.integers(0,200); l = nd-1-rng.integers(0,60); n = rng.integers(7,14)
    elif a == "new": j = rng.integers(nd-90,nd-5); l = nd-1-rng.integers(0,5); n = rng.integers(1,5)
    elif a == "atrisk": j = rng.integers(0,120); l = rng.integers(120,230); n = rng.integers(6,13)
    else: j = rng.integers(0,300); n = rng.integers(1,3); l = min(nd-1, j+(30 if n == 2 else 0))
    l = max(l, j)
    idx = np.sort(rng.choice(np.arange(j,l+1), size=n, p=w[j:l+1]/w[j:l+1].sum()))
    city = rng.choice(cities, p=cp); chan = rng.choice(["App","Web"], p=[.65,.35])
    pref = rng.dirichlet(np.ones(len(cn))*.7)
    for d in idx:
        inv += 1; disc = rng.choice([0,5,10,15,20], p=[.35,.2,.2,.15,.1])
        for _ in range(rng.integers(1,4) + (a == "champion")):
            cat = rng.choice(cn, p=pref); med, sg = cats[cat]
            q = rng.integers(1,7) if cat == "Groceries" else (1 if cat == "Electronics" else rng.choice([1,2], p=[.8,.2]))
            rows.append((f"INV{inv}", f"CUST-{c+1:04d}", days[d], cat, f"SKU-{cat[:3].upper()}{rng.integers(1,13):02d}",
                         int(q), round(float(rng.lognormal(np.log(med), sg)),0), city, rng.choice(["UPI","Card","COD","Wallet"], p=[.55,.2,.18,.07]), chan, int(disc)))
df = pd.DataFrame(rows, columns=["invoice_no","customer_id","order_date","category","product_id","quantity","unit_price","city","payment_mode","channel","discount_pct"])
# returns
r = df.sample(frac=.025, random_state=2).copy()
r["invoice_no"] = "C" + r.invoice_no; r["quantity"] = -r.quantity; r["order_date"] = (r.order_date + pd.to_timedelta(rng.integers(2,11,len(r)),"D")).clip(upper=days[-1])
df = pd.concat([df, r], ignore_index=True)
# ---- mess ----
df["order_date"] = df.order_date.dt.strftime("%Y-%m-%d")
k = rng.random(len(df)) < .05; df.loc[k,"order_date"] = pd.to_datetime(df.loc[k,"order_date"]).dt.strftime("%d/%m/%Y")
df.loc[rng.random(len(df)) < .06, "customer_id"] = np.nan                 # guest checkout
m = rng.random(len(df)) < .07; df.loc[m,"city"] = [x.lower() if i%2 else x.upper()+" " for i,x in enumerate(df.loc[m,"city"])]
df.loc[df.city.str.strip().str.lower()=="bengaluru","city"] = rng.choice(["Bengaluru","Bangalore"], (df.city.str.strip().str.lower()=="bengaluru").sum())
df.loc[rng.choice(len(df),40,replace=False),"unit_price"] = 0
df.loc[rng.choice(len(df),12,replace=False),"quantity"] = rng.choice([999,5000],12)
df = pd.concat([df, df.sample(160, random_state=5)]).sample(frac=1, random_state=8).reset_index(drop=True)
df.to_csv("data/raw_transactions.csv", index=False); print(df.shape, df.customer_id.nunique())
