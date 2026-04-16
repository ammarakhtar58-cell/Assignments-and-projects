# ============================================================
# PYTHON MINI PROJECT ASSIGNMENTS - ALL 25
# ============================================================


# ─────────────────────────────────────────────────────────────
# 1. ATM MACHINE SIMULATOR
# ─────────────────────────────────────────────────────────────

def atm_machine():
    users = {
        'U001': {'pin': 1234, 'balance': 10000},
        'U002': {'pin': 5678, 'balance': 25000},
    }

    user_id = input("Enter User ID: ")
    if user_id not in users:
        print("User not found.")
        return

    pin = int(input("Enter PIN: "))
    if users[user_id]['pin'] != pin:
        print("Incorrect PIN.")
        return

    print("PIN verified. Welcome!")

    while True:
        print("\n1. Balance Inquiry\n2. Deposit\n3. Withdraw\n4. Exit")
        choice = input("Choose option: ")

        if choice == '1':
            print(f"Current Balance: Rs {users[user_id]['balance']}")

        elif choice == '2':
            amount = int(input("Enter deposit amount: "))
            if amount > 0:
                users[user_id]['balance'] += amount
                print(f"Deposited Rs {amount}. New Balance: Rs {users[user_id]['balance']}")
            else:
                print("Invalid amount.")

        elif choice == '3':
            amount = int(input("Enter withdrawal amount: "))
            if amount <= 0:
                print("Invalid amount.")
            elif amount > users[user_id]['balance']:
                print("Insufficient balance.")
            else:
                users[user_id]['balance'] -= amount
                print(f"Withdrawn Rs {amount}. New Balance: Rs {users[user_id]['balance']}")

        elif choice == '4':
            print("Thank you. Goodbye!")
            break
        else:
            print("Invalid option.")


# ─────────────────────────────────────────────────────────────
# 2. STUDENT GRADE MANAGEMENT SYSTEM
# ─────────────────────────────────────────────────────────────

def student_grade_system():
    students = {}

    while True:
        print("\n1. Add Student\n2. View All\n3. Show Topper & Class Average\n4. Exit")
        choice = input("Choose option: ")

        if choice == '1':
            name = input("Student name: ")
            subjects = {}
            n = int(input("How many subjects? "))
            for _ in range(n):
                sub = input("Subject name: ")
                marks = int(input(f"Marks for {sub}: "))
                subjects[sub] = marks
            total = sum(subjects.values())
            average = total / len(subjects)
            students[name] = {'subjects': subjects, 'total': total, 'average': average}
            print(f"Added {name}. Total: {total}, Average: {average:.2f}")

        elif choice == '2':
            if not students:
                print("No students added yet.")
            for name, data in students.items():
                print(f"\n{name} | Total: {data['total']} | Average: {data['average']:.2f}")
                for sub, marks in data['subjects'].items():
                    print(f"  {sub}: {marks}")

        elif choice == '3':
            if not students:
                print("No students added.")
            else:
                topper = max(students, key=lambda x: students[x]['total'])
                class_avg = sum(s['average'] for s in students.values()) / len(students)
                print(f"Topper: {topper} with total {students[topper]['total']}")
                print(f"Class Average: {class_avg:.2f}")

        elif choice == '4':
            break
        else:
            print("Invalid option.")


# ─────────────────────────────────────────────────────────────
# 3. SHOPPING CART SYSTEM
# ─────────────────────────────────────────────────────────────

def shopping_cart():
    menu = {
        'Apple':  30,
        'Milk':   50,
        'Bread':  40,
        'Butter': 80,
        'Eggs':   60,
    }
    cart = {}

    while True:
        print("\n--- Menu ---")
        for item, price in menu.items():
            print(f"  {item}: Rs {price}")

        print("\n1. Add Item\n2. Remove Item\n3. View Cart\n4. Checkout\n5. Exit")
        choice = input("Choose option: ")

        if choice == '1':
            item = input("Item name: ").capitalize()
            if item in menu:
                qty = int(input(f"Quantity of {item}: "))
                cart[item] = cart.get(item, 0) + qty
                print(f"Added {qty} x {item}.")
            else:
                print("Item not found.")

        elif choice == '2':
            item = input("Item to remove: ").capitalize()
            if item in cart:
                del cart[item]
                print(f"Removed {item} from cart.")
            else:
                print("Item not in cart.")

        elif choice == '3':
            if not cart:
                print("Cart is empty.")
            else:
                print("\n--- Your Cart ---")
                for item, qty in cart.items():
                    print(f"  {item} x{qty} = Rs {menu[item] * qty}")

        elif choice == '4':
            if not cart:
                print("Cart is empty.")
            else:
                total = sum(menu[item] * qty for item, qty in cart.items())
                print(f"\nSubtotal: Rs {total}")
                if total > 200:
                    discount = total * 0.10
                    total -= discount
                    print(f"Discount (10%): -Rs {discount:.0f}")
                print(f"Total Bill: Rs {total:.0f}")
                cart.clear()

        elif choice == '5':
            break
        else:
            print("Invalid option.")


# ─────────────────────────────────────────────────────────────
# 4. CONTACT BOOK
# ─────────────────────────────────────────────────────────────

def contact_book():
    contacts = {}

    while True:
        print("\n1. Add Contact\n2. Update Contact\n3. Delete Contact\n4. Search\n5. View All\n6. Exit")
        choice = input("Choose option: ")

        if choice == '1':
            name = input("Name: ")
            phone = input("Phone: ")
            email = input("Email: ")
            contacts[name] = {'phone': phone, 'email': email}
            print(f"Contact '{name}' added.")

        elif choice == '2':
            name = input("Name to update: ")
            if name in contacts:
                contacts[name]['phone'] = input("New phone: ")
                contacts[name]['email'] = input("New email: ")
                print("Updated.")
            else:
                print("Contact not found.")

        elif choice == '3':
            name = input("Name to delete: ")
            if name in contacts:
                del contacts[name]
                print(f"'{name}' deleted.")
            else:
                print("Not found.")

        elif choice == '4':
            name = input("Search name: ")
            if name in contacts:
                c = contacts[name]
                print(f"{name} | Phone: {c['phone']} | Email: {c['email']}")
            else:
                print("Not found.")

        elif choice == '5':
            if not contacts:
                print("No contacts saved.")
            else:
                print("\n--- All Contacts (A-Z) ---")
                for name in sorted(contacts):
                    c = contacts[name]
                    print(f"  {name} | {c['phone']} | {c['email']}")

        elif choice == '6':
            break
        else:
            print("Invalid option.")


# ─────────────────────────────────────────────────────────────
# 5. LIBRARY MANAGEMENT SYSTEM
# ─────────────────────────────────────────────────────────────

def library_system():
    books = {
        'B001': {'title': 'Python Crash Course', 'author': 'Eric Matthes', 'available': True},
        'B002': {'title': 'Clean Code', 'author': 'Robert Martin', 'available': True},
        'B003': {'title': 'The Pragmatic Programmer', 'author': 'Andrew Hunt', 'available': True},
    }

    while True:
        print("\n1. Add Book\n2. Issue Book\n3. Return Book\n4. Search\n5. View All\n6. Exit")
        choice = input("Choose option: ")

        if choice == '1':
            bid = input("Book ID: ")
            title = input("Title: ")
            author = input("Author: ")
            books[bid] = {'title': title, 'author': author, 'available': True}
            print(f"Book '{title}' added.")

        elif choice == '2':
            bid = input("Book ID to issue: ")
            if bid in books:
                if books[bid]['available']:
                    books[bid]['available'] = False
                    print(f"Book '{books[bid]['title']}' issued.")
                else:
                    print("Book already issued.")
            else:
                print("Book not found.")

        elif choice == '3':
            bid = input("Book ID to return: ")
            if bid in books:
                books[bid]['available'] = True
                print(f"Book '{books[bid]['title']}' returned.")
            else:
                print("Book not found.")

        elif choice == '4':
            keyword = input("Search by title or author: ").lower()
            found = [b for b in books.values() if keyword in b['title'].lower() or keyword in b['author'].lower()]
            if found:
                for b in found:
                    status = "Available" if b['available'] else "Issued"
                    print(f"  {b['title']} by {b['author']} [{status}]")
            else:
                print("No matching books.")

        elif choice == '5':
            for bid, b in books.items():
                status = "Available" if b['available'] else "Issued"
                print(f"  [{bid}] {b['title']} by {b['author']} - {status}")

        elif choice == '6':
            break
        else:
            print("Invalid option.")


# ─────────────────────────────────────────────────────────────
# 6. SIMPLE BANKING LEDGER
# ─────────────────────────────────────────────────────────────

def banking_ledger():
    transactions = []
    balance = 0

    while True:
        print("\n1. Deposit\n2. Withdraw\n3. View History\n4. View Balance\n5. Exit")
        choice = input("Choose option: ")

        if choice == '1':
            amount = float(input("Deposit amount: "))
            date = input("Date (dd/mm/yyyy): ")
            balance += amount
            transactions.append({'date': date, 'type': 'Deposit', 'amount': amount})
            print(f"Deposited Rs {amount:.2f}")

        elif choice == '2':
            amount = float(input("Withdrawal amount: "))
            if amount > balance:
                print("Insufficient balance.")
            else:
                date = input("Date (dd/mm/yyyy): ")
                balance -= amount
                transactions.append({'date': date, 'type': 'Withdrawal', 'amount': amount})
                print(f"Withdrawn Rs {amount:.2f}")

        elif choice == '3':
            if not transactions:
                print("No transactions yet.")
            else:
                print(f"\n{'Date':<15}{'Type':<15}{'Amount':>10}")
                print("-" * 40)
                for t in transactions:
                    print(f"{t['date']:<15}{t['type']:<15}Rs {t['amount']:>8.2f}")

        elif choice == '4':
            print(f"Current Balance: Rs {balance:.2f}")

        elif choice == '5':
            break
        else:
            print("Invalid option.")


# ─────────────────────────────────────────────────────────────
# 7. INVENTORY MANAGEMENT SYSTEM
# ─────────────────────────────────────────────────────────────

def inventory_system():
    inventory = {
        'Laptop':  {'quantity': 10, 'price': 50000},
        'Mouse':   {'quantity': 50, 'price': 500},
        'Keyboard':{'quantity': 30, 'price': 800},
    }

    while True:
        print("\n1. Add Product\n2. Update Quantity\n3. View Inventory\n4. Total Value\n5. Exit")
        choice = input("Choose option: ")

        if choice == '1':
            name = input("Product name: ")
            qty = int(input("Quantity: "))
            price = float(input("Price: "))
            inventory[name] = {'quantity': qty, 'price': price}
            print(f"'{name}' added.")

        elif choice == '2':
            name = input("Product name: ")
            if name in inventory:
                qty = int(input("New quantity: "))
                inventory[name]['quantity'] = qty
                print("Updated.")
            else:
                print("Product not found.")

        elif choice == '3':
            print(f"\n{'Product':<15}{'Qty':>8}{'Price':>10}{'Value':>12}")
            print("-" * 47)
            for name, data in inventory.items():
                val = data['quantity'] * data['price']
                print(f"{name:<15}{data['quantity']:>8}{data['price']:>10.2f}{val:>12.2f}")

        elif choice == '4':
            total = sum(d['quantity'] * d['price'] for d in inventory.values())
            print(f"Total Inventory Value: Rs {total:.2f}")

        elif choice == '5':
            break
        else:
            print("Invalid option.")


# ─────────────────────────────────────────────────────────────
# 8. QUIZ GAME
# ─────────────────────────────────────────────────────────────

def quiz_game():
    questions = [
        {
            'question': 'What is the output of print(2 ** 3)?',
            'options': ['A. 6', 'B. 8', 'C. 9', 'D. 23'],
            'answer': 'B'
        },
        {
            'question': 'Which keyword is used to define a function in Python?',
            'options': ['A. function', 'B. define', 'C. def', 'D. fun'],
            'answer': 'C'
        },
        {
            'question': 'What data type is the result of: type([])?',
            'options': ['A. tuple', 'B. dict', 'C. set', 'D. list'],
            'answer': 'D'
        },
        {
            'question': 'Which of these is immutable?',
            'options': ['A. list', 'B. dict', 'C. tuple', 'D. set'],
            'answer': 'C'
        },
        {
            'question': 'What does len("Python") return?',
            'options': ['A. 5', 'B. 6', 'C. 7', 'D. 4'],
            'answer': 'B'
        },
    ]

    score = 0
    print("\n=== PYTHON QUIZ ===")

    for i, q in enumerate(questions, 1):
        print(f"\nQ{i}: {q['question']}")
        for opt in q['options']:
            print(f"  {opt}")
        answer = input("Your answer (A/B/C/D): ").upper()
        if answer == q['answer']:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct answer: {q['answer']}")

    print(f"\n=== RESULT ===")
    print(f"Score: {score}/{len(questions)}")
    if score == len(questions):
        print("Perfect score! Excellent!")
    elif score >= 3:
        print("Good job!")
    else:
        print("Keep practicing!")


# ─────────────────────────────────────────────────────────────
# 9. TO-DO LIST APPLICATION
# ─────────────────────────────────────────────────────────────

def todo_list():
    tasks = []

    while True:
        print("\n1. Add Task\n2. Delete Task\n3. Mark as Done\n4. View Tasks\n5. Exit")
        choice = input("Choose option: ")

        if choice == '1':
            task = input("Task description: ")
            tasks.append({'task': task, 'done': False})
            print(f"Task added: '{task}'")

        elif choice == '2':
            view_tasks(tasks)
            idx = int(input("Task number to delete: ")) - 1
            if 0 <= idx < len(tasks):
                removed = tasks.pop(idx)
                print(f"Deleted: '{removed['task']}'")
            else:
                print("Invalid number.")

        elif choice == '3':
            view_tasks(tasks)
            idx = int(input("Task number to mark done: ")) - 1
            if 0 <= idx < len(tasks):
                tasks[idx]['done'] = True
                print(f"Marked done: '{tasks[idx]['task']}'")
            else:
                print("Invalid number.")

        elif choice == '4':
            view_tasks(tasks)

        elif choice == '5':
            break
        else:
            print("Invalid option.")

def view_tasks(tasks):
    if not tasks:
        print("No tasks.")
    else:
        print("\n--- Tasks ---")
        for i, t in enumerate(tasks, 1):
            status = "[Done]" if t['done'] else "[Pending]"
            print(f"  {i}. {t['task']} {status}")


# ─────────────────────────────────────────────────────────────
# 10. VOTING SYSTEM
# ─────────────────────────────────────────────────────────────

def voting_system():
    candidates = {}
    voters = {}

    print("=== SETUP ===")
    n = int(input("Number of candidates: "))
    for _ in range(n):
        name = input("Candidate name: ")
        candidates[name] = 0

    while True:
        print("\n1. Register Voter\n2. Cast Vote\n3. View Results\n4. Exit")
        choice = input("Choose option: ")

        if choice == '1':
            voter_id = input("Voter ID: ")
            if voter_id in voters:
                print("Voter already registered.")
            else:
                voters[voter_id] = False
                print(f"Voter '{voter_id}' registered.")

        elif choice == '2':
            voter_id = input("Voter ID: ")
            if voter_id not in voters:
                print("Voter not registered.")
            elif voters[voter_id]:
                print("You have already voted.")
            else:
                print("Candidates:", ", ".join(candidates.keys()))
                vote = input("Vote for: ")
                if vote in candidates:
                    candidates[vote] += 1
                    voters[voter_id] = True
                    print(f"Vote cast for '{vote}'.")
                else:
                    print("Invalid candidate.")

        elif choice == '3':
            print("\n--- Results ---")
            for c, v in candidates.items():
                print(f"  {c}: {v} vote(s)")
            if candidates:
                winner = max(candidates, key=candidates.get)
                print(f"Winner: {winner} with {candidates[winner]} vote(s)!")

        elif choice == '4':
            break
        else:
            print("Invalid option.")


# ─────────────────────────────────────────────────────────────
# 11. MOVIE TICKET BOOKING SYSTEM
# ─────────────────────────────────────────────────────────────

def ticket_booking():
    # 3 rows: VIP (row 0), Regular (rows 1-2)
    seats = [['O'] * 5 for _ in range(3)]
    prices = {0: 300, 1: 200, 2: 200}
    row_labels = {0: 'VIP', 1: 'Regular', 2: 'Regular'}

    def display_seats():
        print("\n     " + "  ".join([f"S{i+1}" for i in range(5)]))
        for i, row in enumerate(seats):
            print(f"R{i+1} ({row_labels[i]}): " + "  ".join(row))
        print("O = Available | X = Booked")

    while True:
        print("\n1. View Seats\n2. Book Seat\n3. Exit")
        choice = input("Choose option: ")

        if choice == '1':
            display_seats()

        elif choice == '2':
            display_seats()
            row = int(input("Row (1-3): ")) - 1
            col = int(input("Seat (1-5): ")) - 1
            if 0 <= row < 3 and 0 <= col < 5:
                if seats[row][col] == 'X':
                    print("Seat already booked.")
                else:
                    seats[row][col] = 'X'
                    print(f"Seat booked! Price: Rs {prices[row]}")
            else:
                print("Invalid seat selection.")

        elif choice == '3':
            break
        else:
            print("Invalid option.")


# ─────────────────────────────────────────────────────────────
# 12. EXPENSE TRACKER
# ─────────────────────────────────────────────────────────────

def expense_tracker():
    expenses = []

    while True:
        print("\n1. Add Expense\n2. Category Summary\n3. Monthly Summary\n4. View All\n5. Exit")
        choice = input("Choose option: ")

        if choice == '1':
            category = input("Category (Food/Travel/Shopping/Bills/Other): ")
            amount = float(input("Amount: "))
            date = input("Date (dd/mm/yyyy): ")
            expenses.append({'category': category, 'amount': amount, 'date': date})
            print(f"Expense of Rs {amount:.2f} added under '{category}'.")

        elif choice == '2':
            if not expenses:
                print("No expenses recorded.")
            else:
                summary = {}
                for e in expenses:
                    summary[e['category']] = summary.get(e['category'], 0) + e['amount']
                print("\n--- Category Summary ---")
                for cat, total in summary.items():
                    print(f"  {cat}: Rs {total:.2f}")

        elif choice == '3':
            if not expenses:
                print("No expenses recorded.")
            else:
                monthly = {}
                for e in expenses:
                    month = e['date'][3:]  # mm/yyyy
                    monthly[month] = monthly.get(month, 0) + e['amount']
                print("\n--- Monthly Summary ---")
                for month, total in monthly.items():
                    print(f"  {month}: Rs {total:.2f}")

        elif choice == '4':
            if not expenses:
                print("No expenses.")
            else:
                print(f"\n{'Date':<15}{'Category':<15}{'Amount':>10}")
                print("-" * 42)
                for e in expenses:
                    print(f"{e['date']:<15}{e['category']:<15}Rs {e['amount']:>7.2f}")

        elif choice == '5':
            break
        else:
            print("Invalid option.")


# ─────────────────────────────────────────────────────────────
# 13. UNIQUE WORD COUNTER
# ─────────────────────────────────────────────────────────────

def unique_word_counter():
    import re
    from collections import Counter

    text = input("Enter a paragraph: ")
    # Remove punctuation and lowercase
    words = re.findall(r'\b[a-z]+\b', text.lower())
    unique_words = set(words)
    word_freq = Counter(words)

    print(f"\nTotal words: {len(words)}")
    print(f"Unique words: {len(unique_words)}")
    print("\nTop 5 most frequent words:")
    for word, count in word_freq.most_common(5):
        print(f"  '{word}': {count} time(s)")


# ─────────────────────────────────────────────────────────────
# 14. SIMPLE ADDRESS BOOK WITH TUPLES
# ─────────────────────────────────────────────────────────────

def address_book():
    # Each contact stored as a tuple: (name, phone, city)
    contacts = [
        ("Alice", "9876543210", "Mumbai"),
        ("Bob", "9123456789", "Delhi"),
        ("Charlie", "9988776655", "Pune"),
    ]

    while True:
        print("\n1. Add Contact\n2. Search by Name\n3. View All\n4. Exit")
        choice = input("Choose option: ")

        if choice == '1':
            name = input("Name: ")
            phone = input("Phone: ")
            city = input("City: ")
            contacts.append((name, phone, city))
            print(f"Contact '{name}' added.")

        elif choice == '2':
            search = input("Enter name to search: ").lower()
            results = [c for c in contacts if search in c[0].lower()]
            if results:
                for c in results:
                    print(f"  Name: {c[0]} | Phone: {c[1]} | City: {c[2]}")
            else:
                print("No contact found.")

        elif choice == '3':
            print("\n--- All Contacts ---")
            for c in contacts:
                print(f"  {c[0]} | {c[1]} | {c[2]}")

        elif choice == '4':
            break
        else:
            print("Invalid option.")


# ─────────────────────────────────────────────────────────────
# 15. BANKING CUSTOMER DATABASE
# ─────────────────────────────────────────────────────────────

def banking_database():
    customers = {
        'C001': {'name': 'Ravi Kumar', 'type': 'Savings', 'balance': 15000},
        'C002': {'name': 'Priya Shah', 'type': 'Current', 'balance': 50000},
    }

    while True:
        print("\n1. Add Customer\n2. Deposit\n3. Withdraw\n4. Account Summary\n5. Exit")
        choice = input("Choose option: ")

        if choice == '1':
            cid = input("Customer ID: ")
            name = input("Name: ")
            acc_type = input("Account type (Savings/Current): ")
            balance = float(input("Initial balance: "))
            customers[cid] = {'name': name, 'type': acc_type, 'balance': balance}
            print(f"Account created for '{name}'.")

        elif choice == '2':
            cid = input("Customer ID: ")
            if cid in customers:
                amount = float(input("Deposit amount: "))
                customers[cid]['balance'] += amount
                print(f"Deposited Rs {amount:.2f}. New Balance: Rs {customers[cid]['balance']:.2f}")
            else:
                print("Customer not found.")

        elif choice == '3':
            cid = input("Customer ID: ")
            if cid in customers:
                amount = float(input("Withdrawal amount: "))
                if amount > customers[cid]['balance']:
                    print("Insufficient balance.")
                else:
                    customers[cid]['balance'] -= amount
                    print(f"Withdrawn Rs {amount:.2f}. New Balance: Rs {customers[cid]['balance']:.2f}")
            else:
                print("Customer not found.")

        elif choice == '4':
            for cid, data in customers.items():
                print(f"\n  ID: {cid}")
                print(f"  Name: {data['name']}")
                print(f"  Type: {data['type']}")
                print(f"  Balance: Rs {data['balance']:.2f}")

        elif choice == '5':
            break
        else:
            print("Invalid option.")


# ─────────────────────────────────────────────────────────────
# EXTRA EXERCISES 16-25
# ─────────────────────────────────────────────────────────────

# 16. List Square Generator
def exercise_16():
    squares = [x ** 2 for x in range(1, 21)]
    print("Squares (1-20):", squares)

# 17. Even and Odd Filter
def exercise_17():
    numbers = [1, 4, 7, 2, 9, 14, 6, 3, 11, 8]
    evens = [x for x in numbers if x % 2 == 0]
    odds  = [x for x in numbers if x % 2 != 0]
    print("Original:", numbers)
    print("Evens:", evens)
    print("Odds:", odds)

# 18. Vowel Counter
def exercise_18():
    text = input("Enter a string: ")
    vowels = 'aeiouAEIOU'
    count = sum(1 for ch in text if ch in vowels)
    print(f"Number of vowels: {count}")

# 19. Multiplication Table
def exercise_19():
    n = int(input("Enter a number: "))
    print(f"\nMultiplication Table for {n}:")
    for i in range(1, 11):
        print(f"  {n} x {i} = {n * i}")

# 20. Common Elements Finder
def exercise_20():
    list1 = [1, 2, 3, 4, 5, 6]
    list2 = [4, 5, 6, 7, 8, 9]
    common = [x for x in list1 if x in list2]
    print(f"List 1: {list1}")
    print(f"List 2: {list2}")
    print(f"Common elements: {common}")

# 21. Dictionary from Two Lists
def exercise_21():
    keys   = ['name', 'age', 'city']
    values = ['Alice', 25, 'Mumbai']
    result = dict(zip(keys, values))
    print("Keys:", keys)
    print("Values:", values)
    print("Dictionary:", result)

# 22. Word Length Mapping
def exercise_22():
    words = ['Python', 'is', 'awesome', 'and', 'fun']
    word_lengths = {word: len(word) for word in words}
    print("Word lengths:", word_lengths)

# 23. Prime Numbers in Range 1-100
def exercise_23():
    primes = [
        x for x in range(2, 101)
        if all(x % d != 0 for d in range(2, int(x**0.5) + 1))
    ]
    print("Prime numbers (1-100):", primes)

# 24. Flatten a Nested List
def exercise_24():
    nested = [[1, 2], [3, 4], [5, 6]]
    flat = [item for sublist in nested for item in sublist]
    print("Nested list:", nested)
    print("Flat list:", flat)

# 25. Character Frequency Counter
def exercise_25():
    text = input("Enter a string: ")
    freq = {ch: text.count(ch) for ch in set(text) if ch != ' '}
    print("Character frequencies:")
    for ch, count in sorted(freq.items()):
        print(f"  '{ch}': {count}")


# ─────────────────────────────────────────────────────────────
# MAIN MENU — Run any project
# ─────────────────────────────────────────────────────────────

def main():
    options = {
        '1':  ("ATM Machine Simulator",            atm_machine),
        '2':  ("Student Grade Management System",  student_grade_system),
        '3':  ("Shopping Cart System",             shopping_cart),
        '4':  ("Contact Book",                     contact_book),
        '5':  ("Library Management System",        library_system),
        '6':  ("Simple Banking Ledger",            banking_ledger),
        '7':  ("Inventory Management System",      inventory_system),
        '8':  ("Quiz Game",                        quiz_game),
        '9':  ("To-Do List Application",           todo_list),
        '10': ("Voting System",                    voting_system),
        '11': ("Movie Ticket Booking System",      ticket_booking),
        '12': ("Expense Tracker",                  expense_tracker),
        '13': ("Unique Word Counter",              unique_word_counter),
        '14': ("Address Book with Tuples",         address_book),
        '15': ("Banking Customer Database",        banking_database),
        '16': ("List Square Generator",            exercise_16),
        '17': ("Even and Odd Filter",              exercise_17),
        '18': ("Vowel Counter",                    exercise_18),
        '19': ("Multiplication Table",             exercise_19),
        '20': ("Common Elements Finder",           exercise_20),
        '21': ("Dictionary from Two Lists",        exercise_21),
        '22': ("Word Length Mapping",              exercise_22),
        '23': ("Prime Numbers (1-100)",            exercise_23),
        '24': ("Flatten a Nested List",            exercise_24),
        '25': ("Character Frequency Counter",      exercise_25),
    }

    while True:
        print("\n" + "=" * 50)
        print("     PYTHON MINI PROJECT ASSIGNMENTS")
        print("=" * 50)
        for key, (name, _) in options.items():
            print(f"  {key:>2}. {name}")
        print("   0. Exit")
        print("=" * 50)

        choice = input("Select a project: ").strip()
        if choice == '0':
            print("Goodbye!")
            break
        elif choice in options:
            print(f"\n--- {options[choice][0]} ---")
            options[choice][1]()
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
