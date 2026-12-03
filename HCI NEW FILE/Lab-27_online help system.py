# Chandan Kumar-ROll NO. 25
# Simple Online Help System

help_topics = {
    "login": "To log in, enter your username and password "
             "and click on the Login button.",

    "password": "If you forget your password, click on "
                "Forgot Password and follow the instructions.",

    "registration": "To register, open the registration page, "
                    "fill in your details and click Submit.",

    "payment": "You can make payments using a debit card, "
               "credit card or online banking.",

    "contact": "For help, contact our support team through "
               "email or phone.",

    "download": "To download a file, click on the Download "
                "button and select where you want to save it."
}


def search_help(topic):
    topic = topic.lower().strip()

    found = False

    for key, answer in help_topics.items():
        if topic in key or key in topic:
            print("\nHelp Topic:", key.title())
            print("Answer:", answer)
            found = True

    if not found:
        print("\nSorry! No help topic found.")
        print("Available topics are:")
        for key in help_topics:
            print("-", key.title())


print("===== ONLINE HELP SYSTEM =====")

while True:
    print("\n1. Search Help Topic")
    print("2. View All Help Topics")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        topic = input("Enter the help topic: ")
        search_help(topic)

    elif choice == "2":
        print("\nAvailable Help Topics:")
        for topic in help_topics:
            print("-", topic.title())

    elif choice == "3":
        print("Thank you for using Online Help System!")
        break

    else:
        print("Invalid choice. Please try again.")
