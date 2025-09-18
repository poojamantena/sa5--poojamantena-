
from functools import reduce
from collections import Counter

CHECKOUTS = [
    {"title": "Clean Code", "genre": "CS", "days_out": 9, "due_in_days": -2, "borrower": "Ava"},
    {"title": "Dune", "genre": "SciFi", "days_out": 3, "due_in_days": 7, "borrower": "Ben"},
    {"title": "Dune", "genre": "SciFi", "days_out": 16, "due_in_days": -1, "borrower": "Ava"},
    {"title": "The Pragmatic Programmer", "genre": "CS", "days_out": 1, "due_in_days": 13, "borrower": "Cat"},
    {"title": "Neuromancer", "genre": "SciFi", "days_out": 11, "due_in_days": -3, "borrower": "Dee"},
    {"title": "Braiding Sweetgrass", "genre": "Nonfiction", "days_out": 7, "due_in_days": 2, "borrower": "Eli"},
    {"title": "Clean Code", "genre": "CS", "days_out": 4, "due_in_days": 6, "borrower": "Ben"},
]

# ---- Pure Functional Helpers ----

def get_titles(records):
    return list(map(lambda r: r["title"], records))

def get_genres(records):
    return list(map(lambda r: r["genre"], records))

def top_n_titles(records, n):
    counts = Counter(get_titles(records))
    return sorted(counts.items(), key=lambda x: x[1], reverse=True)[:n]

def genre_counts(records):
    return dict(Counter(get_genres(records)))

def overdue_checkouts(records):
    return list(filter(lambda r: r["due_in_days"] < 0, records))

def format_overdue(records):
    return list(map(lambda r: f"{r['borrower']} - {r['title']} ({abs(r['due_in_days'])} days)", records))

def total_fines(records, fine_per_day=0.50):
    overdue_days = map(lambda r: abs(r["due_in_days"]), overdue_checkouts(records))
    return reduce(lambda a, b: a + b, map(lambda d: d * fine_per_day, overdue_days), 0.0)

if __name__ == "__main__":
    print("Top 3 Titles:")
    for i, (title, count) in enumerate(top_n_titles(CHECKOUTS, 3), start=1):
        print(f"{i}) {title} — {count}")

    print("\nGenre Counts:")
    print(", ".join([f"{g}: {c}" for g, c in genre_counts(CHECKOUTS).items()]))

    print("\nOverdue:")
    for line in format_overdue(overdue_checkouts(CHECKOUTS)):
        print(line)

    print(f"\nTotal Fines: ${total_fines(CHECKOUTS):.2f}")
    