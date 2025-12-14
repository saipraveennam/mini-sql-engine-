import csv
from parser import parse_query
from engine import execute_query

def load_csv(path):
    with open(path, "r", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)

def print_rows(rows):
    if not rows:
        print("(no rows)")
        return
    # headers from keys of first row
    headers = list(rows[0].keys())
    # compute column widths
    col_widths = [len(h) for h in headers]
    for row in rows:
        for i, h in enumerate(headers):
            col_widths[i] = max(col_widths[i], len(str(row.get(h, ""))))
    # header line
    header_line = " | ".join(h.ljust(col_widths[i]) for i, h in enumerate(headers))
    sep_line = "-+-".join("-" * col_widths[i] for i in range(len(headers)))
    print(header_line)
    print(sep_line)
    # rows
    for row in rows:
        line = " | ".join(str(row.get(h, "")).ljust(col_widths[i]) for i, h in enumerate(headers))
        print(line)

def main():
    print("Mini SQL engine CLI")
    csv_path = input("Enter path to CSV file (e.g. samples\\people.csv): ").strip()
    try:
        rows = load_csv(csv_path)
    except FileNotFoundError:
        print("Could not open CSV file. Check the path.")
        return

    print(f"Loaded {len(rows)} rows from {csv_path}")
    print("Type SQL queries, or 'exit' to quit.")

    while True:
        query = input("sql> ").strip()
        if query.lower() in ("exit", "quit"):
            break
        if not query:
            continue
        try:
            parsed = parse_query(query)
            result_rows = execute_query(rows, parsed)
            print_rows(result_rows)
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
