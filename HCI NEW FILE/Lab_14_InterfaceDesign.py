import sys

# Book References
BOOK_DIX = "Dix, A., Finlay, J., Abowd, G. D., & Beale, R. Human–computer interaction (3rd ed.). Pearson, 2008."
BOOK_SHNEIDERMAN = "Shneiderman, B., Plaisant, C., Cohen, M., & Jacobs, S. Designing the user interface: Strategies for effective human–computer interaction (6th ed.). Pearson, 2021."
BOOK_BHATTACHARYA = "Bhattacharya, S. Human–computer interaction (1st ed.). McGraw-Hill, 2019."

# Dataset containing 15 records across the 3 referenced books
guidelines_db = [
    {
        "id": 1,
        "guideline_text": "Principles of Learnability: Ensure predictability, synthesizability, familiarity, generalizability, and consistency to support early learning.",
        "source_book": BOOK_DIX,
        "category": "Usability Principles",
        "lifecycle_activity": "Detailed Interface Design"
    },
    {
        "id": 2,
        "guideline_text": "Principles of Flexibility: Support multi-threading, task migratability, substitutability, and customizability to give users control.",
        "source_book": BOOK_DIX,
        "category": "Usability Principles",
        "lifecycle_activity": "Detailed Interface Design"
    },
    {
        "id": 3,
        "guideline_text": "Principles of Universal Design: Design systems to be accessible by all users under all circumstances regardless of age, disability, or background.",
        "source_book": BOOK_DIX,
        "category": "Universal Design",
        "lifecycle_activity": "Requirements Specification"
    },
    {
        "id": 4,
        "guideline_text": "Prototyping & Iteration: Use rapid low-fidelity paper and software prototypes to explore design spaces before committing to code.",
        "source_book": BOOK_DIX,
        "category": "Software Process",
        "lifecycle_activity": "High-Level Design"
    },
    {
        "id": 5,
        "guideline_text": "Cognitive Walkthrough: Evaluate designs by having experts step through tasks to test if a novice user can discover the next action.",
        "source_book": BOOK_DIX,
        "category": "Evaluation",
        "lifecycle_activity": "Evaluation & Testing"
    },

    {
        "id": 6,
        "guideline_text": "Strive for consistency: Require consistent sequences of actions in similar situations, using identical terminology, layout, and fonts.",
        "source_book": BOOK_SHNEIDERMAN,
        "category": "Golden Rules",
        "lifecycle_activity": "Detailed Interface Design"
    },
    {
        "id": 7,
        "guideline_text": "Offer informative feedback: Provide appropriate, clear system feedback for every user action.",
        "source_book": BOOK_SHNEIDERMAN,
        "category": "Golden Rules",
        "lifecycle_activity": "Detailed Interface Design"
    },
    {
        "id": 8,
        "guideline_text": "Design dialogs to yield closure: Organize action sequences into groups with a clear beginning, middle, and end.",
        "source_book": BOOK_SHNEIDERMAN,
        "category": "Golden Rules",
        "lifecycle_activity": "High-Level Design"
    },
    {
        "id": 9,
        "guideline_text": "Prevent errors and offer simple error handling: Design interfaces so users cannot make serious errors, and provide clear recovery instructions.",
        "source_book": BOOK_SHNEIDERMAN,
        "category": "Golden Rules",
        "lifecycle_activity": "Detailed Interface Design"
    },
    {
        "id": 10,
        "guideline_text": "Support internal locus of control: Ensure experienced users feel in control of the interface rather than controlled by it.",
        "source_book": BOOK_SHNEIDERMAN,
        "category": "Golden Rules",
        "lifecycle_activity": "High-Level Design"
    },

    {
        "id": 11,
        "guideline_text": "Perform Hierarchical Task Analysis (HTA): Decompose user goals into sub-tasks and plans to capture complete user requirements.",
        "source_book": BOOK_BHATTACHARYA,
        "category": "Task Modeling",
        "lifecycle_activity": "Requirements Specification"
    },
    {
        "id": 12,
        "guideline_text": "Apply Keystroke-Level Model (KLM / GOMS): Estimate user execution time during early conceptual design stages.",
        "source_book": BOOK_BHATTACHARYA,
        "category": "Cognitive Modeling",
        "lifecycle_activity": "High-Level Design"
    },
    {
        "id": 13,
        "guideline_text": "Optimize Layout using Fitts' Law: Position target sizes and distances to minimize user movement time in target acquisition.",
        "source_book": BOOK_BHATTACHARYA,
        "category": "Predictive Models",
        "lifecycle_activity": "Detailed Interface Design"
    },
    {
        "id": 14,
        "guideline_text": "Conduct Controlled Empirical Experiments: Use quantitative statistical analysis and eye-tracking to test interface usability.",
        "source_book": BOOK_BHATTACHARYA,
        "category": "Empirical Evaluation",
        "lifecycle_activity": "Evaluation & Testing"
    },
    {
        "id": 15,
        "guideline_text": "Post-Deployment Monitoring: Collect automated user telemetry, logs, and continuous feedback for software maintenance.",
        "source_book": BOOK_BHATTACHARYA,
        "category": "Maintenance",
        "lifecycle_activity": "Maintenance & Support"
    }
]


def display_guidelines(results):
    
    if not results:
        print("\n[!] No matching guidelines found.")
        return

    print(f"\nFound {len(results)} guideline(s):")
    print("=" * 85)
    for r in results:
        print(f"ID:                 {r['id']}")
        print(f"Guideline Text:     {r['guideline_text']}")
        print(f"Source Book:        {r['source_book']}")
        print(f"Category:           {r['category']}")
        print(f"Life Cycle Activity:{r['lifecycle_activity']}")
        print("-" * 85)


def search_by_keyword(keyword):
    """Searches by keyword in text, category, or life cycle activity."""
    kw = keyword.lower()
    matches = [
        g for g in guidelines_db
        if kw in g["guideline_text"].lower()
        or kw in g["category"].lower()
        or kw in g["lifecycle_activity"].lower()
    ]
    display_guidelines(matches)


def search_by_source(source_query):
    """Searches by source book name or author."""
    sq = source_query.lower()
    matches = [
        g for g in guidelines_db
        if sq in g["source_book"].lower()
    ]
    display_guidelines(matches)


def filter_by_lifecycle(activity):
    """Filters guidelines by Software Life Cycle activity."""
    act = activity.lower()
    matches = [
        g for g in guidelines_db
        if act in g["lifecycle_activity"].lower()
    ]
    display_guidelines(matches)


def main():
    
    while True:
        
        print("1. View All 15 Guidelines")
        print("2. Search Guidelines by Keyword")
        print("3. Search Guidelines by Source Book (Dix / Shneiderman / Bhattacharya)")
        print("4. Filter Guidelines by Software Life Cycle Activity")
        print("5. Exit")
        print("===============================")
        
        choice = input("Enter your choice (1-5): ").strip()

        if choice == '1':
            display_guidelines(guidelines_db)
        elif choice == '2':
            kw = input("Enter search keyword (e.g., 'error', 'fitts', 'consistency', 'feedback'): ").strip()
            search_by_keyword(kw)
        elif choice == '3':
            src = input("Enter author or book name (e.g., 'Dix', 'Shneiderman', 'Bhattacharya'): ").strip()
            search_by_source(src)
        elif choice == '4':
            print("\nLife Cycle Activities:")
            print(" - Requirements Specification")
            print(" - High-Level Design")
            print(" - Detailed Interface Design")
            print(" - Evaluation & Testing")
            print(" - Maintenance & Support")
            act = input("Enter life cycle activity: ").strip()
            filter_by_lifecycle(act)
        elif choice == '5':
            print("\nExiting HCI Guidelines Manager.")
            sys.exit()
        else:
            print("\n[!] Invalid selection. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()