"""Compare two assertions against fixed examples, independently of the app."""

EXPECTED = [("NWC204", 8.5)]
EXAMPLES = {
    "Only An": [("NWC204", 8.5)],
    "An and Binh": [("NWC204", 8.5), ("NWC204", 6.0)],
    "Two identical scores": [("NWC204", 8.5), ("NWC204", 8.5)],
    "No results": [],
}


def compare(rows):
    return EXPECTED[0] in rows, rows == EXPECTED


if __name__ == "__main__":
    print("## Which assertion checks the entire response?\n")
    print("| Fixed example | Contains the expected row | Exact list |")
    print("|---|---|---|")
    for label, rows in EXAMPLES.items():
        contains, exact = compare(rows)
        print(f"| {label} | {contains} | {exact} |")
    print("\nThese are fixed examples, not responses from the gradebook.")
