''''Write a program (Python recommended) that stores a collection of at least 15 interface design guidelines as records with fields such as:  guideline text, source book and category. The program should:

Let the user search guidelines by keyword or source.
Classify each guideline into the software life cycle activity it most likely applies to.'''

import string
import re

# Small Book Database
BOOKS_DB = [
    {"title": "Human-Computer Interaction", "author": "Dix", "year": "2008", "city": "London"},
    {"title": "Designing the User Interface", "author": "Shneiderman", "year": "2021", "city": "Boston"},
    {"title": "Human-Computer Interaction", "author": "Bhattacharya", "year": "2019", "city": "Delhi"},
    {"title": "The Design of Everyday Things", "author": "Norman", "year": "2013", "city": "New York"},
    {"title": "Clean Code", "author": "Martin", "year": "2008", "city": "Boston"}
]

# Dictionary for fixing common spelling mistakes (Typos)
TYPO_MAP = {
    "boks": "books", "bok": "book", "auther": "author", "writter": "author",
    "shniderman": "shneiderman", "bhatacharya": "bhattacharya", "serch": "search",
    "fnd": "find", "publshed": "published", "yr": "year", "cty": "city",
    "londn": "london", "dlhi": "delhi", "bostn": "boston"
}

# Dictionary for mapping Synonyms to standard keywords
SYNONYM_MAP = {
    "novel": "book", "novels": "book", "textbook": "book", "books": "book",
    "writer": "author", "written": "author",
    "find": "search", "show": "search", "get": "search", "list": "search", "give": "search",
    "how many": "count", "total": "count", "number": "count"
}


def normalise_text(text):
    """
    Step (i): Lowercase text, remove punctuation, fix typos, and map synonyms.
    """
    # 1. Convert to lowercase
    text = text.lower()

    # 2. Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # 3. Fix typos word by word
    words = text.split()
    fixed_words = [TYPO_MAP.get(word, word) for word in words]
    text = " ".join(fixed_words)

    # 4. Map synonyms to standard terms
    for synonym, standard in SYNONYM_MAP.items():
        text = re.sub(r'\b' + re.escape(synonym) + r'\b', standard, text)

    return text


def recognise_intent(norm_text):
    """
    Step (ii): Recognise what the user wants to do (Intent).
    """
    if "exit" in norm_text or "quit" in norm_text or "bye" in norm_text:
        return "EXIT"
    elif "help" in norm_text:
        return "HELP"
    elif "count" in norm_text:
        return "COUNT_BOOKS"
    elif "search" in norm_text or "book" in norm_text or "author" in norm_text:
        return "SEARCH_BOOK"
    else:
        return "UNKNOWN"


def extract_entities(norm_text):
    """
    Step (iii): Extract entities (author, year, city, number) from normalized text.
    """
    entities = {
        "author": None,
        "year": None,
        "city": None,
        "number": None
    }

    # Build lookup maps from database for known authors and cities
    known_authors = {book["author"].lower(): book["author"] for book in BOOKS_DB}
    known_cities = {book["city"].lower(): book["city"] for book in BOOKS_DB}

    for word in norm_text.split():
        if word in known_authors:
            entities["author"] = known_authors[word]
        if word in known_cities:
            entities["city"] = known_cities[word]

    # Handle multi-word city name
    if "new york" in norm_text:
        entities["city"] = "New York"

    # Extract 4-digit publication year (e.g., 2008, 2021)
    year_match = re.search(r'\b(19\d{2}|20\d{2})\b', norm_text)
    if year_match:
        entities["year"] = year_match.group(1)

    # Extract standalone count/limit number (e.g., '1' or '2' books)
    num_match = re.search(r'\b(\d{1,2})\b', norm_text)
    if num_match:
        entities["number"] = int(num_match.group(1))

    return entities


def generate_response(raw_query):
    """
    Step (iv): Respond with result, clarification question, or help message.
    """
    # Run Steps (i), (ii), and (iii)
    norm_text = normalise_text(raw_query)
    intent = recognise_intent(norm_text)
    entities = extract_entities(norm_text)

    # Display internal NLI processing steps (useful for lab evaluation)
    print(f"  [Normalised]: '{norm_text}'")
    print(f"  [Intent]:     {intent}")
    print(f"  [Entities]:   {entities}")

    if intent == "EXIT":
        return "EXIT_SIGNAL"

    if intent == "HELP":
        return ("Help: Ask me to search books by author (Dix, Shneiderman, Bhattacharya, Norman, Martin), "
                "year (e.g., 2008), or city (London, Boston, Delhi, New York). Type 'exit' to quit.")

    if intent == "UNKNOWN":
        return "Sorry, I did not understand that. Type 'help' to see examples of what you can ask."

    if intent == "COUNT_BOOKS":
        return f"There are {len(BOOKS_DB)} books available in the database."

    # Check if SEARCH_BOOK query is incomplete (no author, year, or city specified)
    if not any([entities["author"], entities["year"], entities["city"]]):
        return "Clarification: Your query is incomplete. Please specify an author, publication year, or city."

    # Filter books based on extracted entities
    results = BOOKS_DB
    if entities["author"]:
        results = [b for b in results if b["author"] == entities["author"]]
    if entities["year"]:
        results = [b for b in results if b["year"] == entities["year"]]
    if entities["city"]:
        results = [b for b in results if b["city"] == entities["city"]]
    if entities["number"]:
        results = results[:entities["number"]]

    if not results:
        return "No matching books found in the database."

    output_lines = ["Matching Books Found:"]
    for b in results:
        output_lines.append(f"  - '{b['title']}' by {b['author']} ({b['year']}, {b['city']})")
    return "\n".join(output_lines)


def main():
    print("=" * 70)
    print("         NATURAL LANGUAGE INTERFACE (NLI) - BOOK DATABASE             ")
    print("=" * 70)
    print("Type your question in plain English (or type 'help' / 'exit').\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue

        reply = generate_response(user_input)
        if reply == "EXIT_SIGNAL":
            print("System: Goodbye!")
            break

        print(f"System: {reply}\n" + "-" * 70)


if __name__ == "__main__":
    main()


    # Output You: Give books from Dlhi