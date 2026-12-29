#!/usr/bin/env python3
"""Generate deterministic synthetic multi-source seed CSVs for Coastline Retail Group Week 1.

Uses fictional names, .example email addresses, and ACMA-reserved fictional Australian
mobile numbers (+61491570000 to +61491570999). No real customer data.
"""
import csv
import pathlib
import random

OUT = pathlib.Path(__file__).resolve().parents[2] / "seed" / "week-1"
RNG = random.Random(20261229)

FIRST_NAMES = [
    "Oliver", "Charlotte", "Jack", "Amelia", "Noah", "Isla",
    "William", "Mia", "Henry", "Grace", "Leo", "Chloe",
    "Thomas", "Ava", "Lucas", "Zoe", "Alexander", "Hannah",
    "Ethan", "Ruby", "Sam", "Ella", "Liam", "Sofia",
    "Daniel", "Lucy", "James", "Matilda", "Benjamin", "Freya",
]
LAST_NAMES = [
    "Bennett", "Carter", "Nguyen", "Patel", "Thompson", "Walker",
    "Mitchell", "Turner", "Campbell", "Parker", "Evans", "Edwards",
    "Collins", "Stewart", "Morris", "Rogers", "Cook", "Morgan",
    "Bell", "Murphy", "Bailey", "Cooper", "Richardson", "Cox",
    "Howard", "Ward", "Brooks", "Kelly", "Sanders", "Price",
]
STORES = [
    ("NSW-BON", "Bondi Junction", "NSW", "2022"),
    ("NSW-PAR", "Parramatta", "NSW", "2150"),
    ("NSW-NEW", "Newcastle", "NSW", "2300"),
    ("NSW-WOL", "Wollongong", "NSW", "2500"),
    ("VIC-MEL", "Melbourne Central", "VIC", "3000"),
    ("VIC-CHA", "Chadstone", "VIC", "3148"),
    ("VIC-GEE", "Geelong", "VIC", "3220"),
    ("VIC-STH", "South Yarra", "VIC", "3141"),
]
TIERS = ["Bronze", "Silver", "Gold"]


def write_csv(name, fieldnames, rows):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / name
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {path.relative_to(OUT.parents[1])} ({len(rows)} rows)")


def make_people():
    people = []
    for i in range(30):
        fn = FIRST_NAMES[i]
        ln = LAST_NAMES[i]
        store_code, suburb, state, postcode = STORES[i % len(STORES)]
        people.append({
            "idx": i + 1,
            "first": fn,
            "last": ln,
            "email": f"{fn.lower()}.{ln.lower()}{i+1}@coastline-demo.example",
            "alt_email": f"{fn.lower()}{i+1}.personal@coastline-demo.example",
            "phone": f"+61491570{100 + i:03d}",
            "store_code": store_code,
            "suburb": suburb,
            "state": state,
            "postcode": postcode,
        })
    return people


def main():
    people = make_people()
    pos_customers, ecom_customers, loyalty_members = [], [], []
    truth = []

    def add_pos(p, first=None, email=None, phone=None, updated="2026-12-01T10:00:00Z"):
        pid = f"POS-{p['idx']:04d}"
        pos_customers.append({
            "pos_customer_id": pid,
            "first_name": first or p["first"],
            "last_name": p["last"],
            "email": email if email is not None else p["email"],
            "phone": phone if phone is not None else p["phone"],
            "home_store_code": p["store_code"],
            "state": p["state"],
            "updated_at": updated,
        })
        return pid

    def add_ecom(p, first=None, email=None, phone=None, opt_in="true", updated="2026-12-10T14:00:00Z"):
        eid = f"ECOM-{p['idx']:04d}"
        ecom_customers.append({
            "ecom_customer_id": eid,
            "first_name": first or p["first"],
            "last_name": p["last"],
            "email": email if email is not None else p["email"],
            "phone": phone if phone is not None else p["phone"],
            "suburb": p["suburb"],
            "state": p["state"],
            "postcode": p["postcode"],
            "marketing_opt_in": opt_in,
            "updated_at": updated,
        })
        return eid

    def add_loyalty(p, first=None, email=None, phone=None, opt_in="true", updated="2026-12-15T09:00:00Z"):
        lid = f"LOY-{p['idx']:04d}"
        loyalty_members.append({
            "loyalty_member_id": lid,
            "first_name": first or p["first"],
            "last_name": p["last"],
            "email": email if email is not None else p["email"],
            "phone": phone if phone is not None else p["phone"],
            "tier": TIERS[p["idx"] % len(TIERS)],
            "points_balance": str(RNG.randint(150, 4800)),
            "enrolled_date": f"2026-0{(p['idx'] % 9) + 1}-15",
            "marketing_opt_in": opt_in,
            "updated_at": updated,
        })
        return lid

    # Cohort 1 (1..6): exact 3-system matches
    for p in people[0:6]:
        add_pos(p); add_ecom(p); add_loyalty(p)
        truth.append({"person_id": f"P-{p['idx']:02d}", "cohort": "exact_3way", "sources": "POS+ECOM+LOY"})

    # Cohort 2 (7..10): email-change / phone-only matches (POS + ECOM + LOY, alt email in LOY)
    for p in people[6:10]:
        add_pos(p, updated="2026-11-20T10:00:00Z")
        add_ecom(p, updated="2026-12-05T10:00:00Z")
        add_loyalty(p, email=p["alt_email"], updated="2026-12-18T12:00:00Z")
        truth.append({"person_id": f"P-{p['idx']:02d}", "cohort": "phone_match_alt_email", "sources": "POS+ECOM+LOY"})

    # Cohort 3 (11..14): case/nickname variants with same email (POS + ECOM + LOY)
    for p in people[10:14]:
        nick = p["first"][:3] if len(p["first"]) > 4 else p["first"]
        add_pos(p, email=p["email"].upper())
        add_ecom(p, first=nick, email=f" {p['email']} ")
        add_loyalty(p, opt_in="false")
        truth.append({"person_id": f"P-{p['idx']:02d}", "cohort": "normalisation_variant", "sources": "POS+ECOM+LOY"})

    # Cohort 4 (15..18): 2-system matches (POS + ECOM only)
    for p in people[14:18]:
        add_pos(p)
        add_ecom(p)
        truth.append({"person_id": f"P-{p['idx']:02d}", "cohort": "exact_2way_pos_ecom", "sources": "POS+ECOM"})

    # Adjust single-source counts cleanly: 6 exact 3-way + 4 phone-only + 4 normalisation + 4 2-way = 18 multi-system,
    # plus 4 POS-only, 4 ECOM-only, 4 LOY-only = 12 single-source (totals: POS=22, ECOM=22, LOY=18, 62 profile rows across 30 unique people).
    for p in people[18:22]:
        add_pos(p)
        truth.append({"person_id": f"P-{p['idx']:02d}", "cohort": "pos_only", "sources": "POS"})
    for p in people[22:26]:
        add_ecom(p)
        truth.append({"person_id": f"P-{p['idx']:02d}", "cohort": "ecom_only", "sources": "ECOM"})
    for p in people[26:30]:
        add_loyalty(p)
        truth.append({"person_id": f"P-{p['idx']:02d}", "cohort": "loyalty_only", "sources": "LOY"})

    # Orders: 30 POS orders, 30 ECOM orders (AUD, 10% GST included)
    pos_orders = []
    for i in range(30):
        cust = pos_customers[i % len(pos_customers)]
        subtotal = round(RNG.uniform(45.0, 420.0), 2)
        gst = round(subtotal * 0.10, 2)
        pos_orders.append({
            "pos_order_id": f"PORD-{1001 + i}",
            "pos_customer_id": cust["pos_customer_id"],
            "store_code": cust["home_store_code"],
            "order_date": f"2026-12-{(i % 27) + 1:02d}T11:30:00Z",
            "subtotal_aud": f"{subtotal:.2f}",
            "gst_aud": f"{gst:.2f}",
            "total_aud": f"{subtotal + gst:.2f}",
            "channel": "In-Store",
        })

    ecom_orders = []
    for i in range(30):
        cust = ecom_customers[i % len(ecom_customers)]
        subtotal = round(RNG.uniform(60.0, 580.0), 2)
        gst = round(subtotal * 0.10, 2)
        ecom_orders.append({
            "ecom_order_id": f"EORD-{2001 + i}",
            "ecom_customer_id": cust["ecom_customer_id"],
            "order_date": f"2026-12-{(i % 27) + 1:02d}T19:15:00Z",
            "subtotal_aud": f"{subtotal:.2f}",
            "gst_aud": f"{gst:.2f}",
            "total_aud": f"{subtotal + gst:.2f}",
            "channel": "Online",
        })

    write_csv("pos_customers.csv",
              ["pos_customer_id", "first_name", "last_name", "email", "phone", "home_store_code", "state", "updated_at"],
              pos_customers)
    write_csv("ecom_customers.csv",
              ["ecom_customer_id", "first_name", "last_name", "email", "phone", "suburb", "state", "postcode", "marketing_opt_in", "updated_at"],
              ecom_customers)
    write_csv("loyalty_members.csv",
              ["loyalty_member_id", "first_name", "last_name", "email", "phone", "tier", "points_balance", "enrolled_date", "marketing_opt_in", "updated_at"],
              loyalty_members)
    write_csv("pos_orders.csv",
              ["pos_order_id", "pos_customer_id", "store_code", "order_date", "subtotal_aud", "gst_aud", "total_aud", "channel"],
              pos_orders)
    write_csv("ecom_orders.csv",
              ["ecom_order_id", "ecom_customer_id", "order_date", "subtotal_aud", "gst_aud", "total_aud", "channel"],
              ecom_orders)
    write_csv("expected_ground_truth.csv", ["person_id", "cohort", "sources"], truth)

    total_profiles = len(pos_customers) + len(ecom_customers) + len(loyalty_members)
    print(f"Summary: {total_profiles} profile rows across {len(truth)} unique synthetic people "
          f"(POS={len(pos_customers)}, ECOM={len(ecom_customers)}, LOY={len(loyalty_members)})")


if __name__ == "__main__":
    main()
