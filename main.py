import json

# Load users
def load_users():
    try:
        with open("users.json", "r") as file:
            return json.load(file)
    except:
        return {}

# Save users
def save_users(users):
    with open("users.json", "w") as file:
        json.dump(users, file, indent=4)

# Create user
def create_user(username, password):
    users = load_users()
    if username in users:
        print("User already exists!")
    else:
        users[username] = {
            "password": password,
            "locked": False
        }
        save_users(users)
        print("User created successfully!")

# Reset password
def reset_password(username, new_password):
    users = load_users()
    if username in users:
        users[username]["password"] = new_password
        save_users(users)
        print("Password reset successful!")
    else:
        print("User not found!")

# Lock user
def lock_user(username):
    users = load_users()
    if username in users:
        users[username]["locked"] = True
        save_users(users)
        print("User locked!")
    else:
        print("User not found!")

create_user("john", "1234")
reset_password("john", "abcd")
lock_user("john")



# Load tickets
def load_tickets():
    try:
        with open("tickets.json", "r") as file:
            return json.load(file)
    except:
        return []

# Save tickets
def save_tickets(tickets):
    with open("tickets.json", "w") as file:
        json.dump(tickets, file, indent=4)

# Create ticket
def create_ticket(user, issue, priority):
    tickets = load_tickets()
    ticket = {
        "id": len(tickets) + 1,
        "user": user,
        "issue": issue,
        "priority": priority,
        "status": "Open"
    }
    tickets.append(ticket)
    save_tickets(tickets)
    print("Ticket created!")

# View tickets
def view_tickets():
    tickets = load_tickets()
    for t in tickets:
        print(t)

# Resolve ticket
def resolve_ticket(ticket_id):
    tickets = load_tickets()
    for t in tickets:
        if t["id"] == ticket_id:
            t["status"] = "Resolved"
    save_tickets(tickets)
    print("Ticket resolved!")


create_ticket("john", "WiFi not working", "High")
view_tickets()
resolve_ticket(1)
view_tickets()
