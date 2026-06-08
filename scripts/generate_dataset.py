"""
Personal Finance Intelligence — Synthetic Dataset Generator
Generates 500 users, 50,000 transactions across 12 months.
"""

import random
import csv
from datetime import datetime, timedelta
from collections import defaultdict

# ── Config ──────────────────────────────────────────────────────────
NUM_USERS = 500
NUM_TRANSACTIONS = 50_000
START_DATE = datetime(2025, 6, 1)
END_DATE = datetime(2026, 5, 31)
OUTPUT_FILE = "transactions.csv"
USERS_FILE = "users.csv"

SEED = 42
random.seed(SEED)

# ── Categories & Merchants ──────────────────────────────────────────
CATEGORY_CONFIG = {
    "Food": {
        "merchants": [
            "Swiggy", "Zomato", "McDonald's", "Domino's", "Starbucks",
            "Subway", "KFC", "Pizza Hut", "Haldiram's", "Barbeque Nation",
            "Chai Point", "Freshmenu", "Burger King", "Dunkin' Donuts", "Baskin Robbins"
        ],
        "amount_range": (50, 2500),
        "weight": 0.30,  # 30% of transactions
    },
    "Travel": {
        "merchants": [
            "Uber", "Ola", "MakeMyTrip", "IRCTC", "IndiGo",
            "Rapido", "RedBus", "Yatra", "Cleartrip", "SpiceJet",
            "Air India", "Vistara", "GoFirst", "EaseMyTrip", "ixigo"
        ],
        "amount_range": (100, 15000),
        "weight": 0.15,
    },
    "EMI": {
        "merchants": [
            "HDFC Bank EMI", "SBI Card EMI", "Bajaj Finserv EMI", "ICICI EMI",
            "Axis Bank EMI", "Kotak EMI", "Yes Bank EMI", "IndusInd EMI",
            "Capital First EMI", "Tata Capital EMI"
        ],
        "amount_range": (2000, 25000),
        "weight": 0.10,
    },
    "Subscriptions": {
        "merchants": [
            "Netflix", "Spotify", "Amazon Prime", "Hotstar", "YouTube Premium",
            "Apple Music", "Zee5", "SonyLIV", "Audible", "Adobe CC",
            "Microsoft 365", "Google One", "iCloud", "LinkedIn Premium", "Coursera"
        ],
        "amount_range": (99, 1500),
        "weight": 0.10,
    },
    "Shopping": {
        "merchants": [
            "Amazon", "Flipkart", "Myntra", "Ajio", "Nykaa",
            "Meesho", "Snapdeal", "Tata CLiQ", "Reliance Digital", "Croma",
            "Decathlon", "H&M", "Zara", "IKEA", "BigBasket"
        ],
        "amount_range": (200, 20000),
        "weight": 0.20,
    },
    "Healthcare": {
        "merchants": [
            "Apollo Pharmacy", "PharmEasy", "1mg", "Netmeds", "MedPlus",
            "Practo", "Apollo 24|7", "Dr. Lal PathLabs", "Thyrocare", "Max Healthcare",
            "Fortis", "Manipal Hospital", "Narayana Health", "Medlife", "Cult.fit"
        ],
        "amount_range": (100, 10000),
        "weight": 0.15,
    },
}

CITIES = [
    "Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai",
    "Kolkata", "Pune", "Ahmedabad", "Jaipur", "Lucknow",
    "Chandigarh", "Kochi", "Indore", "Nagpur", "Bhopal",
    "Coimbatore", "Visakhapatnam", "Surat", "Vadodara", "Guwahati"
]

FIRST_NAMES = [
    "Aarav", "Vivaan", "Aditya", "Vihaan", "Arjun", "Sai", "Reyansh", "Ayaan", "Krishna", "Ishaan",
    "Ananya", "Diya", "Myra", "Sara", "Aanya", "Aadhya", "Ira", "Priya", "Kavya", "Riya",
    "Rohan", "Karan", "Neha", "Pooja", "Rahul", "Sneha", "Amit", "Divya", "Vikram", "Meera",
    "Raj", "Simran", "Varun", "Nisha", "Akash", "Tanvi", "Harsh", "Ankita", "Nikhil", "Swati",
    "Dev", "Pallavi", "Manish", "Shruti", "Gaurav", "Aparna", "Siddharth", "Bhavna", "Kunal", "Jyoti"
]

LAST_NAMES = [
    "Sharma", "Patel", "Singh", "Kumar", "Reddy", "Gupta", "Joshi", "Mehta", "Shah", "Verma",
    "Nair", "Iyer", "Rao", "Das", "Mishra", "Agarwal", "Bhatia", "Kapoor", "Malhotra", "Chopra",
    "Sinha", "Pandey", "Tiwari", "Saxena", "Desai", "Kulkarni", "Menon", "Pillai", "Chatterjee", "Banerjee"
]


def random_date(start: datetime, end: datetime) -> datetime:
    """Return a random datetime between start and end."""
    delta = end - start
    random_seconds = random.randint(0, int(delta.total_seconds()))
    return start + timedelta(seconds=random_seconds)


def generate_users(n: int) -> list[dict]:
    """Generate n user records with demographic info."""
    users = []
    used_emails = set()

    for uid in range(1, n + 1):
        first = random.choice(FIRST_NAMES)
        last = random.choice(LAST_NAMES)
        city = random.choice(CITIES)

        # Join date spread across the year (some joined earlier for cohort analysis)
        join_date = random_date(
            START_DATE - timedelta(days=180),  # some users joined 6 months before window
            END_DATE - timedelta(days=30)
        )

        # Monthly income between 20k and 2L (realistic Indian range)
        monthly_income = round(random.gauss(65000, 25000))
        monthly_income = max(20000, min(200000, monthly_income))

        # Create unique email
        email_base = f"{first.lower()}.{last.lower()}"
        email = f"{email_base}{uid}@email.com"
        while email in used_emails:
            email = f"{email_base}{random.randint(100,999)}@email.com"
        used_emails.add(email)

        users.append({
            "user_id": uid,
            "first_name": first,
            "last_name": last,
            "email": email,
            "city": city,
            "join_date": join_date.strftime("%Y-%m-%d"),
            "monthly_income": monthly_income,
        })

    return users


def pick_category() -> str:
    """Weighted random category selection."""
    categories = list(CATEGORY_CONFIG.keys())
    weights = [CATEGORY_CONFIG[c]["weight"] for c in categories]
    return random.choices(categories, weights=weights, k=1)[0]


def generate_amount(category: str, is_anomaly: bool = False) -> float:
    """Generate a realistic transaction amount for the category."""
    lo, hi = CATEGORY_CONFIG[category]["amount_range"]

    if is_anomaly:
        # Anomalous transactions: 3x–6x normal range
        amount = random.uniform(hi * 3, hi * 6)
    else:
        # Log-normal-ish: most transactions cluster low, some are high
        mean = (lo + hi) / 2
        std = (hi - lo) / 3
        amount = random.gauss(mean, std)
        amount = max(lo, min(hi, amount))

    return round(amount, 2)


def generate_transactions(users: list[dict], n: int) -> list[dict]:
    """Generate n transaction records with realistic patterns."""
    transactions = []

    # Pre-compute user join dates for filtering
    user_join_dates = {u["user_id"]: datetime.strptime(u["join_date"], "%Y-%m-%d") for u in users}
    user_cities = {u["user_id"]: u["city"] for u in users}
    user_ids = [u["user_id"] for u in users]

    # Select ~2% of users to have anomalous months (for fraud-adjacent detection)
    anomaly_users = set(random.sample(user_ids, k=max(1, int(len(user_ids) * 0.02))))
    anomaly_months = {}
    for uid in anomaly_users:
        # Pick 1-2 random months for the anomaly
        anomaly_months[uid] = random.sample(range(1, 13), k=random.randint(1, 2))

    # Track per-user monthly spend for realistic distribution
    user_tx_count = defaultdict(int)

    for txn_id in range(1, n + 1):
        # Weighted user selection: some users transact more than others
        user_id = random.choice(user_ids)
        user_tx_count[user_id] += 1

        join_dt = user_join_dates[user_id]
        # Transaction must be after join date and within our window
        tx_start = max(join_dt, START_DATE)
        if tx_start >= END_DATE:
            tx_start = START_DATE  # fallback

        tx_date = random_date(tx_start, END_DATE)
        tx_month = tx_date.month

        category = pick_category()

        # Check if this is an anomalous transaction
        is_anomaly = (user_id in anomaly_users and tx_month in anomaly_months.get(user_id, []))
        # Only ~30% of transactions in anomaly months are actually anomalous
        if is_anomaly:
            is_anomaly = random.random() < 0.30

        amount = generate_amount(category, is_anomaly)
        merchant = random.choice(CATEGORY_CONFIG[category]["merchants"])

        # 80% chance transaction is in user's home city, 20% elsewhere
        if random.random() < 0.80:
            city = user_cities[user_id]
        else:
            city = random.choice(CITIES)

        transactions.append({
            "transaction_id": txn_id,
            "user_id": user_id,
            "date": tx_date.strftime("%Y-%m-%d"),
            "amount": amount,
            "category": category,
            "merchant": merchant,
            "city": city,
        })

    # Sort by date for realism
    transactions.sort(key=lambda x: x["date"])

    # Re-assign sequential transaction IDs after sorting
    for i, txn in enumerate(transactions, 1):
        txn["transaction_id"] = i

    return transactions


def save_csv(data: list[dict], filename: str):
    """Write list of dicts to CSV."""
    if not data:
        print(f"⚠️  No data to write for {filename}")
        return

    fieldnames = list(data[0].keys())
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

    print(f"✅ Saved {len(data):,} rows → {filename}")


def print_summary(users, transactions):
    """Print dataset summary stats."""
    print("\n" + "=" * 50)
    print("📊 DATASET SUMMARY")
    print("=" * 50)
    print(f"  Users:          {len(users):,}")
    print(f"  Transactions:   {len(transactions):,}")

    # Date range
    dates = [t["date"] for t in transactions]
    print(f"  Date Range:     {min(dates)} → {max(dates)}")

    # Amount stats
    amounts = [t["amount"] for t in transactions]
    avg_amt = sum(amounts) / len(amounts)
    print(f"  Avg Amount:     ₹{avg_amt:,.2f}")
    print(f"  Min Amount:     ₹{min(amounts):,.2f}")
    print(f"  Max Amount:     ₹{max(amounts):,.2f}")
    print(f"  Total Volume:   ₹{sum(amounts):,.2f}")

    # Category distribution
    print("\n  Category Distribution:")
    cat_counts = defaultdict(int)
    cat_amounts = defaultdict(float)
    for t in transactions:
        cat_counts[t["category"]] += 1
        cat_amounts[t["category"]] += t["amount"]

    for cat in sorted(cat_counts.keys()):
        pct = cat_counts[cat] / len(transactions) * 100
        print(f"    {cat:<16} {cat_counts[cat]:>6,} txns ({pct:5.1f}%)  |  ₹{cat_amounts[cat]:>12,.2f}")

    # City distribution (top 5)
    print("\n  Top 5 Cities:")
    city_counts = defaultdict(int)
    for t in transactions:
        city_counts[t["city"]] += 1
    for city, count in sorted(city_counts.items(), key=lambda x: -x[1])[:5]:
        print(f"    {city:<16} {count:>6,} txns")

    print("=" * 50)


# ── Main ────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("🔧 Generating users...")
    users = generate_users(NUM_USERS)

    print("🔧 Generating transactions...")
    transactions = generate_transactions(users, NUM_TRANSACTIONS)

    print("💾 Saving CSVs...")
    save_csv(users, USERS_FILE)
    save_csv(transactions, OUTPUT_FILE)

    print_summary(users, transactions)
    print("\n🎉 Dataset generation complete!")
