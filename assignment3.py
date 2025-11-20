'''
Name: Md Furkan Khan
Enrollment: 0157AL231123
College: LNCTS
Branch: AIML
Batch: 5
Batch Time: 10:30 - 12:10
'''

import sys
import random
import json
from datetime import datetime
from collections import defaultdict

students = {}
logged_user = ''
logged = False
SCORE_FILE = "quiz_scores.txt"

# Sample quiz questions by category
quizzes = {
    "DSA": [
        ("What is the average time complexity of Quick Sort?", ["O(n^2)", "O(n log n)", "O(n)", "O(log n)"], 2),
        ("Which tree traversal visits the root node last?", ["Inorder", "Preorder", "Postorder", "Breadth-First"], 3),
        ("A hash table's worst-case search time is what complexity?", ["O(1)", "O(log n)", "O(n)", "O(n^2)"], 3),
        ("What is the space complexity of an array?", ["O(1)", "O(n)", "O(n^2)", "O(log n)"], 2),
        ("Which technique resolves hash collisions by probing adjacent slots?", ["Chaining", "Linear Probing", "Quadratic Probing", "Rehashing"], 2)
    ],
    "DBMS": [
        ("Which normal form deals with removing transitive dependencies?", ["1NF", "2NF", "3NF", "BCNF"], 3),
        ("The concept of Atomicity (A) in ACID properties ensures what?", ["All or nothing", "Data accuracy", "Isolation of transactions", "Durability of changes"], 1),
        ("Which type of database handles key-value or document data for web scalability?", ["Relational DB", "Object-Oriented DB", "Distributed DB", "NoSQL DB"], 4),
        ("What SQL keyword is used to return only matching rows from both tables?", ["LEFT JOIN", "FULL JOIN", "INNER JOIN", "CROSS JOIN"], 3),
        ("Which transaction isolation level allows 'Dirty Reads'?", ["Read Committed", "Repeatable Read", "Serializable", "Read Uncommitted"], 4)
    ],
    "PYTHON": [
        ("Which built-in type is *immutable*?", ["List", "Dictionary", "Set", "Tuple"], 4),
        ("What will [1, 2] + [3, 4] result in?", ["4", "[4, 6]", "[1, 2, 3, 4]", "Error"], 3),
        ("What is the purpose of the __init__ method in a Python class?", ["To define the class", "To destroy an object", "To initialize object attributes", "To inherit from a parent class"], 3),
        ("Which list method is generally O(1) in time complexity?", ["insert(0, x)", "remove(x)", "append(x)", "sort()"], 3),
        ("What is the name given to a function that calls itself?", ["Closure", "Decorator", "Generator", "Recursion"], 4)
    ]
}


def merge_intervals(v):
    v.sort()
    res = []
    for p in v:
        if not res or p[0] > res[-1][1]:
            res.append(list(p))
        else:
            res[-1][1] = max(res[-1][1], p[1])
    return res


def save_score(username, category, marks, total):
    """Save quiz score to a text file"""
    entry = {
        "username": username,
        "category": category,
        "marks": f"{marks}/{total}",
        "datetime": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    with open(SCORE_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")


def quiz():
    global logged_user, logged
    if not logged:
        print("Please login first.")
        main()
        return

    print("\n=== QUIZ TIME ===")
    print("Categories available: DSA, DBMS, PYTHON")
    category = input("Enter category: ").upper()

    if category not in quizzes:
        print("Invalid category.")
        main()
        return

    questions = random.sample(quizzes[category], len(quizzes[category]))
    score = 0
    total = len(questions)

    for idx, (q, opts, ans) in enumerate(questions, 1):
        print(f"\nQ{idx}. {q}")
        for i, o in enumerate(opts, 1):
            print(f"{i}. {o}")
        try:
            choice = int(input("Enter option (1-4): "))
            if choice == ans:
                score += 1
        except:
            print("Invalid input.")

    print(f"\nYou scored {score}/{total}")
    save_score(logged_user, category, score, total)
    print("Score saved successfully.")
    main()


def register():
    global students
    username = input("Enter username: ")
    if username in students:
        print("Username already exists.")
        main()
        return
    password = input("Enter password: ")
    name = input("Enter full name: ")
    roll_no = input("Enter roll number: ")
    branch = input("Enter branch: ")
    year = input("Enter year: ")
    email = input("Enter email: ")
    phone = input("Enter phone: ")
    address = input("Enter address: ")
    dob = input("Enter date of birth: ")
    gender = input("Enter gender: ")
    students[username] = {
        'password': password,
        'name': name,
        'roll_no': roll_no,
        'branch': branch,
        'year': year,
        'email': email,
        'phone': phone,
        'address': address,
        'dob': dob,
        'gender': gender
    }
    print("Registration successful.")
    main()


def login():
    global logged_user, logged
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username in students and students[username]['password'] == password:
        logged_user = username
        logged = True
        print("Login successful.")
    else:
        print("Invalid username or password.")
    main()


def show_profile():
    global logged_user, logged
    if not logged:
        print("Please login first.")
    else:
        user = students[logged_user]
        print("\nStudent Profile")
        for k, v in user.items():
            if k != 'password':
                print(f"{k.capitalize()}: {v}")
    main()


def update_profile():
    global logged_user, logged
    if not logged:
        print("Please login first.")
    else:
        user = students[logged_user]
        print("Enter new details (leave blank to keep current):")
        for field in user:
            if field != 'password':
                new_val = input(f"{field.capitalize()} ({user[field]}): ")
                if new_val.strip():
                    user[field] = new_val
        students[logged_user] = user
        print("Profile updated successfully.")
    main()


def logout():
    global logged_user, logged
    if logged:
        logged_user = ''
        logged = False
        print("Logged out successfully.")
    else:
        print("No user logged in.")
    main()


def terminate():
    exit()


def main():
    print("\nWelcome to LNCT")
    response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Profile
        4. Update profile
        5. Logout
        6. Main Menu
        7. Exit
        8. Quiz

            select option 1/2/3/4/5/6/7/8: ''')

    if response == '1':
        register()
    elif response == '2':
        login()
    elif response == '3':
        show_profile()
    elif response == '4':
        update_profile()
    elif response == '5':
        logout()
    elif response == '6':
        main()
    elif response == '7':
        terminate()
    elif response == '8':
        quiz()
    else:
        print("Invalid Choice, Please select correct option")
        main()


print("Welcome to LNCT Student System")
main()