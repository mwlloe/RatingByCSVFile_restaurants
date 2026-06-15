# Available files
available_files = [
    "avg_dataset.csv",
    "large_dataset.csv",
    "mini_dataset.csv",
    "small_dataset.csv"
]

LINE = "-" * 60


def read_data(filename):
    """Reads file and returns a list of cleaned lines."""
    with open(filename, "r") as file:
        return [line.strip() for line in file]


# Ask for filename until valid
while True:
    filename = input("Enter the filename (or 'exit'): ")

    if filename.lower() == "exit":
        print("Goodbye.")
        quit()

    if filename in available_files:
        break

    print("Error! Filename not in available list.\n")


# Load data once
reviews = read_data(filename)

# Main search loop
while True:
    word_choice = input('Enter a word or "exit": ').lower()

    if word_choice == "exit":
        break

    total_reviews = 0
    good_reviews = 0
    medium_reviews = 0
    bad_reviews = 0

    for review in reviews:
        words = review.lower().split()

        # Check if review contains searched word
        if word_choice in words:
            total_reviews += 1

            if "good" in words:
                good_reviews += 1
            elif "medium" in words:
                medium_reviews += 1
            elif "bad" in words:
                bad_reviews += 1

    print()
    print(LINE)
    print(f"Ratings for word: {word_choice}")
    print(f"Total reviews containing '{word_choice}': {total_reviews}")
    print()

    print(f"{'Category':<15}{'Count'}")
    print(LINE)
    print(f"{'Good':<15}{good_reviews}")
    print(f"{'Medium':<15}{medium_reviews}")
    print(f"{'Bad':<15}{bad_reviews}")
    print(LINE)
    print()

print("Goodbye.")