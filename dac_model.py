import random

users = ["Administrator", "Ayanat", "Alice", "Bob", "David", "Emma"]

objects = ["Object1", "Object2", "Object3",
           "Object4", "Object5", "Object6"]

READ = 4
WRITE = 2
DELEGATE = 1
FULL_ACCESS = 7
DENY = 0


def generate_matrix():
    matrix = []

    for user in users:
        if user == "Administrator":
            permissions = [FULL_ACCESS] * len(objects)
        else:
            permissions = [
                random.randint(0, 7) for obj in objects
            ]

        matrix.append(permissions)

    return matrix


access_matrix = generate_matrix()

print("Variant 20 - Access Matrix")
print()

print(f"{'User':<16}", end="")

for obj in objects:
    print(f"{obj:>10}", end="")

print()

for i in range(len(users)):
    print(f"{users[i]:<16}", end="")

    for permission in access_matrix[i]:
        print(f"{permission:>10}", end="")

    print()

def decode_permissions(value):
    if value == DENY:
        return "Full Denial"

    if value == FULL_ACCESS:
        return "Full Access"

    permissions = []

    if value & READ:
        permissions.append("Read")

    if value & WRITE:
        permissions.append("Write")

    if value & DELEGATE:
        permissions.append("Delegate Rights")

    return ", ".join(permissions)


print("\nDecoded Access Matrix:")

print(f"{'User':<16}", end="")

for obj in objects:
    print(f"{obj:>25}", end="")

print()

for i in range(len(users)):
    print(f"{users[i]:<16}", end="")

    for permission in access_matrix[i]:
        print(f"{decode_permissions(permission):>25}", end="")

    print()

def has_permission(user_index, object_index, permission):
    value = access_matrix[user_index][object_index]

    return (value & permission) == permission

def show_user_permissions(user_index):
    print("\nYour permissions:")

    for i in range(len(objects)):
        value = access_matrix[user_index][i]
        print(f"{objects[i]}: {decode_permissions(value)}")


def login():
    while True:
        username = input("\nUser: ").strip()

        if username in users:
            user_index = users.index(username)

            print("Identification succeeded.")
            print(f"Welcome to the system, {username}!")

            show_user_permissions(user_index)

            return user_index

        else:
            print("Identification failed.")
            print("Unknown user. Please try again.")


def select_object():
    try:
        number = int(input("Which object (1-6)? "))

        if 1 <= number <= len(objects):
            return number - 1

    except ValueError:
        pass

    print("Invalid object number.")
    return None


def execute_operation(user_index, command):
    object_index = select_object()

    if object_index is None:
        return

    if command == "read":
        permission = READ
    else:
        permission = WRITE

    if has_permission(user_index, object_index, permission):
        print("Operation succeeded.")
    else:
        print("Operation denied.")
        print("You do not have permission to perform this action.")


def grant_permission(user_index):
    object_index = select_object()

    if object_index is None:
        return

    if not has_permission(user_index, object_index, DELEGATE):
        print("Operation denied. No delegation rights.")
        return

    right = input(
        "Which right is being granted (read/write/delegate)? "
    ).strip().lower()

    rights = {
        "read": READ,
        "write": WRITE,
        "delegate": DELEGATE
    }

    if right not in rights:
        print("Invalid permission.")
        return

    permission = rights[right]

    if not has_permission(user_index, object_index, permission):
        print("Operation denied. You do not possess this right.")
        return

    target_user = input(
        "To which user is the right being granted? "
    ).strip()

    if target_user not in users:
        print("Unknown user.")
        return

    target_index = users.index(target_user)

    access_matrix[target_index][object_index] |= permission

    print("Operation succeeded.")
    print(f"Updated permissions for {target_user}:")
    print(
        f"{objects[object_index]}: "
        f"{decode_permissions(access_matrix[target_index][object_index])}"
    )


def user_session(user_index):
    while True:
        command = input(
            "\nAwaiting your commands> "
        ).strip().lower()

        if command == "read" or command == "write":
            execute_operation(user_index, command)

        elif command == "grant":
            grant_permission(user_index)

        elif command == "quit":
            print(f"Session for {users[user_index]} ended.")
            print("Goodbye!")
            break

        else:
            print("Unknown command.")
            print("Available commands: read, write, grant, quit")


while True:
    current_user = login()
    user_session(current_user)

