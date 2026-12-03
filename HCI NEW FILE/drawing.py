
# Simple Drawing Package

shapes = {}

def draw():
    name = input("Enter shape name: ")
    shape_type = input("Enter shape type (Circle/Rectangle/Square): ")
    shapes[name] = {
        "type": shape_type,
        "position": [0, 0],
        "rotation": 0
    }
    print(name, "drawn successfully!")


def move():
    name = input("Enter shape name to move: ")

    if name in shapes:
        x = int(input("Enter new X position: "))
        y = int(input("Enter new Y position: "))
        shapes[name]["position"] = [x, y]
        print(name, "moved successfully!")
    else:
        print("Shape not found!")


def copy():
    name = input("Enter shape name to copy: ")

    if name in shapes:
        new_name = input("Enter name for copied shape: ")
        shapes[new_name] = {
            "type": shapes[name]["type"],
            "position": shapes[name]["position"].copy(),
            "rotation": shapes[name]["rotation"]
        }
        print("Shape copied successfully!")
    else:
        print("Shape not found!")


def delete():
    name = input("Enter shape name to delete: ")

    if name in shapes:
        del shapes[name]
        print(name, "deleted successfully!")
    else:
        print("Shape not found!")


def rotate():
    name = input("Enter shape name to rotate: ")

    if name in shapes:
        angle = int(input("Enter rotation angle: "))
        shapes[name]["rotation"] = (
            shapes[name]["rotation"] + angle
        ) % 360
        print(name, "rotated successfully!")
    else:
        print("Shape not found!")


def display():
    print("\n--- Drawing Area ---")

    if not shapes:
        print("No shapes available.")
    else:
        for name, details in shapes.items():
            print("Name:", name)
            print("Type:", details["type"])
            print("Position:", details["position"])
            print("Rotation:", details["rotation"], "degrees")
            print("-------------------")


# Main Program
while True:
    print("\n===== DRAWING PACKAGE =====")
    print("1. Draw")
    print("2. Move")
    print("3. Copy")
    print("4. Delete")
    print("5. Rotate")
    print("6. Display Shapes")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        draw()
    elif choice == "2":
        move()
    elif choice == "3":
        copy()
    elif choice == "4":
        delete()
    elif choice == "5":
        rotate()
    elif choice == "6":
        display()
    elif choice == "7":
        print("Exiting Drawing Package. Thank you!")
        break
    else:
        print("Invalid choice! Please try again.")
