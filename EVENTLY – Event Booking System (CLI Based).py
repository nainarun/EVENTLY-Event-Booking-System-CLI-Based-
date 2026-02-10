import sqlite3
from datetime import datetime

# Connect Database
conn = sqlite3.connect("evently.db")
cursor = conn.cursor()


# Create Tables
def create_tables():

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS events(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        venue TEXT,
        date TEXT,
        total_seats INTEGER,
        available_seats INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS bookings(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        event_id INTEGER,
        seats INTEGER,
        booking_date TEXT
    )
    """)

    conn.commit()


# Add Event
def add_event():

    name = input("Event Name: ")
    venue = input("Venue: ")
    date = input("Date (YYYY-MM-DD): ")
    seats = int(input("Total Seats: "))

    cursor.execute("""
    INSERT INTO events(name,venue,date,total_seats,available_seats)
    VALUES(?,?,?,?,?)
    """, (name, venue, date, seats, seats))

    conn.commit()

    print("Event Added Successfully ✅")


# View Events
def view_events():

    cursor.execute("SELECT * FROM events")
    data = cursor.fetchall()

    if not data:
        print("No Events Found ❌")
        return

    print("\nAvailable Events:")

    for e in data:
        print(f"ID:{e[0]} | {e[1]} | {e[2]} | Date:{e[3]} | Seats:{e[5]}")


# Register User
def add_user():

    name = input("User Name: ")
    phone = input("Phone: ")

    cursor.execute("""
    INSERT INTO users(name,phone)
    VALUES(?,?)
    """, (name, phone))

    conn.commit()

    print("User Registered ✅")


# View Users
def view_users():

    cursor.execute("SELECT * FROM users")
    data = cursor.fetchall()

    if not data:
        print("No Users ❌")
        return

    print("\nRegistered Users:")

    for u in data:
        print(f"ID:{u[0]} | {u[1]} | {u[2]}")


# Book Ticket
def book_ticket():

    user_id = input("User ID: ")
    event_id = input("Event ID: ")
    seats = int(input("Number of Seats: "))

    cursor.execute("""
    SELECT available_seats FROM events WHERE id=?
    """, (event_id,))

    event = cursor.fetchone()

    if not event:
        print("Event Not Found ❌")
        return

    if event[0] < seats:
        print("Not Enough Seats ❌")
        return

    date = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("""
    INSERT INTO bookings(user_id,event_id,seats,booking_date)
    VALUES(?,?,?,?)
    """, (user_id, event_id, seats, date))

    cursor.execute("""
    UPDATE events
    SET available_seats = available_seats - ?
    WHERE id=?
    """, (seats, event_id))

    conn.commit()

    print("Booking Successful ✅")


# View Bookings
def view_bookings():

    cursor.execute("""
    SELECT b.id, u.name, e.name, b.seats, b.booking_date
    FROM bookings b
    JOIN users u ON b.user_id=u.id
    JOIN events e ON b.event_id=e.id
    """)

    data = cursor.fetchall()

    if not data:
        print("No Bookings ❌")
        return

    print("\nBooking History:")

    for b in data:
        print(f"ID:{b[0]} | User:{b[1]} | Event:{b[2]} | Seats:{b[3]} | Date:{b[4]}")


# Cancel Booking
def cancel_booking():

    bid = input("Booking ID: ")

    cursor.execute("""
    SELECT event_id, seats FROM bookings WHERE id=?
    """, (bid,))

    booking = cursor.fetchone()

    if not booking:
        print("Booking Not Found ❌")
        return

    cursor.execute("""
    UPDATE events
    SET available_seats = available_seats + ?
    WHERE id=?
    """, (booking[1], booking[0]))

    cursor.execute("""
    DELETE FROM bookings WHERE id=?
    """, (bid,))

    conn.commit()

    print("Booking Cancelled ✅")


# Main Menu
def main():

    create_tables()

    while True:

        print("\n====== EVENTLY – Event Booking System ======")
        print("1. Add Event")
        print("2. View Events")
        print("3. Register User")
        print("4. View Users")
        print("5. Book Ticket")
        print("6. View Bookings")
        print("7. Cancel Booking")
        print("8. Exit")

        choice = input("Choose (1-8): ")

        if choice == "1":
            add_event()

        elif choice == "2":
            view_events()

        elif choice == "3":
            add_user()

        elif choice == "4":
            view_users()

        elif choice == "5":
            book_ticket()

        elif choice == "6":
            view_bookings()

        elif choice == "7":
            cancel_booking()

        elif choice == "8":
            print("Thank You for Using EVENTLY ❤️")
            break

        else:
            print("Invalid Choice ❌")


# Start Program
if __name__ == "__main__":
    main()