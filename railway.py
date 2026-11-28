# ==============================================================================
#                                                           RAILDESK
# ==============================================================================
# A comprehensive management system for train ticket bookings, cancellations,
# retiring room reservations, train schedules, and loco pilot administration.
# ==============================================================================

import csv
import os
import random
from datetime import datetime, date

# ---------------- CONFIGURATION & CONSTANTS ----------------

FILENAME = "Records.csv"
ROOM_FILENAME = "RetiringRooms.csv"

ADMIN_PINS = ["123", "ANSH009"]

CSV_HEADERS = [
    "PNR", "Name", "Age", "Gender", "Mobile",
    "From", "To", "Train", "Coach",
    "Seat", "Date", "Fare"
]

ROOM_HEADERS = [
    "Booking_ID", "Station", "Guest_Name", "Mobile",
    "Room_Type", "Room_No", "Duration_Hrs", "Checkin_Date", "Total_Bill"
]

# Train Fleet & Associated Information (5 Trains)
TRAINS = [
    {
        "name": "Rajdhani Express",
        "departure": "06:00 AM",
        "arrival": "02:00 PM",
        "frequency": "Daily",
        "pilot_id": "LP-101",
        "pilot_name": "Rajesh Sharma"
    },
    {
        "name": "Vande Bharat Express",
        "departure": "08:30 AM",
        "arrival": "01:30 PM",
        "frequency": "Mon-Sat",
        "pilot_id": "LP-102",
        "pilot_name": "Vikram Singh"
    },
    {
        "name": "Amrit Bharat Express",
        "departure": "11:00 AM",
        "arrival": "09:00 PM",
        "frequency": "Daily",
        "pilot_id": "LP-103",
        "pilot_name": "Amit Kumar"
    },
    {
        "name": "Shatabdi Express",
        "departure": "07:15 AM",
        "arrival": "01:45 PM",
        "frequency": "Daily",
        "pilot_id": "LP-104",
        "pilot_name": "Suresh Verma"
    },
    {
        "name": "Tejas Express",
        "departure": "03:30 PM",
        "arrival": "10:15 PM",
        "frequency": "Tue-Sun",
        "pilot_id": "LP-105",
        "pilot_name": "Priya Sharma"
    }
]

# Coach Options and Fares
COACHES = {
    "1": ("Sleeper", 500),
    "2": ("1st AC", 3000),
    "3": ("2nd AC", 2000),
    "4": ("3rd AC", 1200)
}

# Retiring Room Types and Hourly Rates
ROOM_TYPES = {
    "1": ("AC", 100),
    "2": ("Non-AC", 50)
}


# ---------------- FILE MANAGEMENT HELPERS ----------------

def init_file():
    """Ensure the ticket records CSV file exists with proper headers."""
    if not os.path.exists(FILENAME):
        with open(FILENAME, 'w', newline='') as f:
            csv.writer(f).writerow(CSV_HEADERS)


def init_room_file():
    """Ensure the retiring rooms CSV file exists with proper headers."""
    if not os.path.exists(ROOM_FILENAME):
        with open(ROOM_FILENAME, 'w', newline='') as f:
            csv.writer(f).writerow(ROOM_HEADERS)


def read_records():
    """Read and return all ticket booking records."""
    init_file()
    records = []
    with open(FILENAME, 'r', newline='') as f:
        reader = csv.reader(f)
        next(reader, None)  # Skip header row
        for row in reader:
            if row:
                records.append(row)
    return records


def read_room_records():
    """Read and return all retiring room booking records."""
    init_room_file()
    records = []
    with open(ROOM_FILENAME, 'r', newline='') as f:
        reader = csv.reader(f)
        next(reader, None)  # Skip header row
        for row in reader:
            if row:
                records.append(row)
    return records


def gen_pnr():
    """Generate a unique random PNR (e.g., '42B')."""
    return f"{random.randint(10, 99)}{chr(random.randint(65, 75))}"


def gen_room_id():
    """Generate a unique random Room Booking ID (e.g., 'RR-38D')."""
    return f"RR-{random.randint(10, 99)}{chr(random.randint(65, 75))}"


# ---------------- INPUT VALIDATION HELPERS ----------------

def get_valid_station(prompt):
    """Prompt for and validate a station name (letters only)."""
    while True:
        station = input(prompt).strip().title()
        if station and station.replace(" ", "").isalpha():
            return station
        print("Invalid station! Please enter letters only.")


def get_valid_name(prompt):
    """Prompt for and validate a person's name (letters only)."""
    while True:
        name = input(prompt).strip().title()
        if name and name.replace(" ", "").isalpha():
            return name
        print("Invalid name! Please enter letters only.")


def get_valid_mobile(prompt="Enter 10-digit mobile number: "):
    """Prompt for and validate a 10-digit mobile number."""
    while True:
        mobile = input(prompt).strip()
        if len(mobile) == 10 and mobile.isdigit():
            return mobile
        print("Invalid mobile number! Please enter exactly 10 digits.")


def get_valid_age(prompt="Enter passenger age (1-120): "):
    """Prompt for and validate passenger age."""
    while True:
        age_str = input(prompt).strip()
        if age_str.isdigit() and 1 <= int(age_str) <= 120:
            return int(age_str)
        print("Invalid age! Please enter a number between 1 and 120.")


def get_valid_gender():
    """Prompt for and validate passenger gender."""
    while True:
        gender = input("Enter gender (Male/Female/Transgender): ").strip().capitalize()
        if gender in ["Male", "Female", "Transgender"]:
            return gender
        print("Please enter Male, Female, or Transgender.")


def get_valid_date(prompt="Enter date (DD/MM/YYYY): "):
    """Prompt for and validate date. Rejects any date before the execution date (today)."""
    while True:
        d_str = input(prompt).strip()
        parts = [p.strip() for p in d_str.split("/")]
        if len(parts) == 3 and all(p.isdigit() for p in parts) and len(parts[2]) == 4:
            clean_str = f"{int(parts[0]):02d}/{int(parts[1]):02d}/{parts[2]}"
            try:
                input_date = datetime.strptime(clean_str, "%d/%m/%Y").date()
                today = date.today()
                if input_date < today:
                    print(f"Invalid date! Date cannot be before today's date ({today.strftime('%d/%m/%Y')}).")
                    continue
                if input_date.year > 2035:
                    print("Invalid date! Year cannot exceed 2035.")
                    continue
                return input_date.strftime("%d/%m/%Y")
            except ValueError:
                pass
        print("Invalid date! Please enter a valid date in DD/MM/YYYY format.")


def get_choice(prompt, max_opt):
    """Prompt for a numbered menu choice between 1 and max_opt."""
    while True:
        ch = input(prompt).strip()
        if ch.isdigit() and 1 <= int(ch) <= max_opt:
            return ch
        print(f"Invalid choice! Please enter a number between 1 and {max_opt}.")


# ---------------- TRAIN TICKET FUNCTIONS ----------------

def book_ticket():
    """Handle booking of a train ticket."""
    print("\n" + "=" * 50)
    print(f"{'BOOK TRAIN TICKET':^50}")
    print("=" * 50)

    # 1. Source and Destination Stations
    start = get_valid_station("Enter starting station: ")
    while True:
        end = get_valid_station("Enter destination station: ")
        if start.lower() != end.lower():
            break
        print("Source and destination stations cannot be the same!")

    # 2. Train Selection (5 Trains)
    print("\n--- Available Trains ---")
    for idx, t in enumerate(TRAINS, 1):
        print(f"{idx}. {t['name']:<24} (Dep: {t['departure']} | Arr: {t['arrival']})")
    t_ch = get_choice("Select train (1-5): ", len(TRAINS))
    train = TRAINS[int(t_ch) - 1]["name"]

    # 3. Coach Selection
    print("\n--- Select Coach ---")
    for k, (c_name, c_fare) in COACHES.items():
        print(f"{k}. {c_name:<10} (Rs. {c_fare})")
    c_ch = get_choice("Enter coach choice (1-4): ", len(COACHES))
    coach, fare = COACHES[c_ch]

    # 4. Passenger Details
    name = get_valid_name("Enter passenger name: ")
    mobile = get_valid_mobile("Enter 10-digit mobile number: ")
    age = get_valid_age("Enter passenger age: ")
    gender = get_valid_gender()
    travel_date = get_valid_date("Enter travel date (DD/MM/YYYY): ")

    # 5. Seat Number & PNR Generation
    seat_num = random.randint(1, 72)
    seat_no = f"S-{seat_num}"
    pnr = gen_pnr()

    # 6. Save Record
    with open(FILENAME, 'a', newline='') as f:
        csv.writer(f).writerow([
            pnr, name, age, gender, mobile,
            start, end, train, coach, seat_no, travel_date, fare
        ])

    # 7. Print Polished Confirmation Receipt
    print("\n+" + "-" * 42 + "+")
    print(f"|{'TICKET BOOKED SUCCESSFULLY!':^42}|")
    print("+" + "-" * 42 + "+")
    print(f"| PNR Number   : {pnr:<25} |")
    print(f"| Passenger    : {name:<25} |")
    print(f"| Mobile No.   : {mobile:<25} |")
    print(f"| Age / Gender : {f'{age} / {gender}':<25} |")
    print(f"| Route        : {f'{start} -> {end}':<25} |")
    print(f"| Train        : {train:<25} |")
    print(f"| Coach        : {coach:<25} |")
    print(f"| Seat Number  : {seat_no:<25} |")
    print(f"| Travel Date  : {travel_date:<25} |")
    print(f"| Total Fare   : Rs. {fare:<21} |")
    print("+" + "-" * 42 + "+")
    print(f"[SMS Alert] Ticket details & PNR {pnr} sent to +91-{mobile}\n")


def check_ticket():
    """Search and display ticket details using PNR or Mobile Number."""
    print("\n" + "=" * 50)
    print(f"{'SEARCH TRAIN TICKET':^50}")
    print("=" * 50)
    query = input("Enter PNR number or 10-digit Mobile number: ").strip()
    if not query:
        print("Search query cannot be empty.")
        return

    records = read_records()
    matched = [r for r in records if r and (r[0].upper() == query.upper() or r[4] == query)]

    if matched:
        print(f"\nFound {len(matched)} ticket(s):")
        for r in matched:
            print("\n+" + "-" * 42 + "+")
            print(f"| PNR Number   : {r[0]:<25} |")
            print(f"| Passenger    : {r[1]:<25} |")
            print(f"| Age / Gender : {f'{r[2]} / {r[3]}':<25} |")
            print(f"| Mobile No.   : {r[4]:<25} |")
            print(f"| Route        : {f'{r[5]} -> {r[6]}':<25} |")
            print(f"| Train        : {r[7]:<25} |")
            print(f"| Coach        : {r[8]:<25} |")
            print(f"| Seat Number  : {r[9]:<25} |")
            print(f"| Travel Date  : {r[10]:<25} |")
            print(f"| Total Fare   : Rs. {r[11]:<21} |")
            print("+" + "-" * 42 + "+")
    else:
        print(f"No ticket found matching: {query}")


def cancel_ticket():
    """Cancel a booked ticket using PNR."""
    print("\n" + "=" * 50)
    print(f"{'CANCEL TRAIN TICKET':^50}")
    print("=" * 50)
    pnr = input("Enter PNR number to cancel: ").strip().upper()
    records = read_records()

    target = None
    remaining = []
    for r in records:
        if r and r[0].upper() == pnr:
            target = r
        else:
            remaining.append(r)

    if not target:
        print(f"No ticket found with PNR: {pnr}")
        return

    print("\n--- Ticket Found ---")
    print(f"Passenger : {target[1]}")
    print(f"Mobile    : {target[4]}")
    print(f"Route     : {target[5]} to {target[6]}")
    print(f"Train     : {target[7]}")
    print(f"Date      : {target[10]}")

    confirm = input("\nAre you sure you want to cancel this ticket? (yes/no): ").strip().lower()
    if confirm in ["yes", "y"]:
        with open(FILENAME, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(CSV_HEADERS)
            writer.writerows(remaining)
        print(f"\nTicket with PNR {pnr} cancelled successfully.")
        if target[4] != "N/A":
            print(f"[SMS Alert] Cancellation confirmation for PNR {pnr} sent to +91-{target[4]}")
    else:
        print("Ticket cancellation aborted.")


# ---------------- RETIRING ROOM FUNCTIONS ----------------

def retiring_room():
    """Handle booking of a railway station retiring room."""
    print("\n" + "=" * 50)
    print(f"{'RETIRING ROOM BOOKING':^50}")
    print("=" * 50)

    station = get_valid_station("Enter station name: ")
    name = get_valid_name("Enter guest name: ")
    mobile = get_valid_mobile("Enter 10-digit mobile number: ")

    # Stay Duration (1-72 hours)
    while True:
        h_input = input("Enter stay duration in hours (1-72): ").strip()
        if h_input.isdigit() and 1 <= int(h_input) <= 72:
            hrs = int(h_input)
            break
        print("Please enter hours between 1 and 72.")

    # Room Type Selection
    print("\n--- Select Room Type ---")
    for k, (r_name, r_rate) in ROOM_TYPES.items():
        print(f"{k}. {r_name:<10} (Rs. {r_rate}/hr)")
    r_ch = get_choice("Choose room type (1-2): ", len(ROOM_TYPES))
    room, rate = ROOM_TYPES[r_ch]

    checkin_date = get_valid_date("Enter check-in date (DD/MM/YYYY): ")

    # Generate Details & Compute Bill
    room_no = f"R-{random.randint(1, 30):02d}"
    booking_id = gen_room_id()
    total = hrs * rate

    # Save Record
    with open(ROOM_FILENAME, 'a', newline='') as f:
        csv.writer(f).writerow([
            booking_id, station, name, mobile,
            room, room_no, hrs, checkin_date, total
        ])

    # Print Polished Confirmation Receipt
    print("\n+" + "-" * 42 + "+")
    print(f"|{'ROOM BOOKED SUCCESSFULLY!':^42}|")
    print("+" + "-" * 42 + "+")
    print(f"| Booking ID   : {booking_id:<25} |")
    print(f"| Station      : {station:<25} |")
    print(f"| Guest Name   : {name:<25} |")
    print(f"| Mobile No.   : {mobile:<25} |")
    print(f"| Room Type    : {room:<25} |")
    print(f"| Room Number  : {room_no:<25} |")
    print(f"| Check-in Date: {checkin_date:<25} |")
    print(f"| Duration     : {f'{hrs} hour(s)':<25} |")
    print(f"| Total Bill   : Rs. {total:<21} |")
    print("+" + "-" * 42 + "+")
    print(f"[SMS Alert] Room booking confirmation & ID {booking_id} sent to +91-{mobile}\n")


def check_room_booking():
    """Search and display retiring room booking details."""
    print("\n" + "=" * 50)
    print(f"{'SEARCH RETIRING ROOM BOOKING':^50}")
    print("=" * 50)
    query = input("Enter Booking ID (e.g. RR-12A) or 10-digit Mobile number: ").strip()
    if not query:
        print("Search query cannot be empty.")
        return

    records = read_room_records()
    matched = [r for r in records if r and (r[0].upper() == query.upper() or r[3] == query)]

    if matched:
        print(f"\nFound {len(matched)} room booking(s):")
        for r in matched:
            print("\n+" + "-" * 42 + "+")
            print(f"| Booking ID   : {r[0]:<25} |")
            print(f"| Station      : {r[1]:<25} |")
            print(f"| Guest Name   : {r[2]:<25} |")
            print(f"| Mobile No.   : {r[3]:<25} |")
            print(f"| Room Type    : {r[4]:<25} |")
            print(f"| Room Number  : {r[5]:<25} |")
            print(f"| Duration     : {f'{r[6]} hour(s)':<25} |")
            print(f"| Check-in Date: {r[7]:<25} |")
            print(f"| Total Bill   : Rs. {r[8]:<21} |")
            print("+" + "-" * 42 + "+")
    else:
        print(f"No retiring room booking found matching: {query}")


def cancel_room_booking():
    """Cancel a retiring room reservation."""
    print("\n" + "=" * 50)
    print(f"{'CANCEL RETIRING ROOM BOOKING':^50}")
    print("=" * 50)
    b_id = input("Enter Booking ID to cancel (e.g. RR-12A): ").strip().upper()
    records = read_room_records()

    target = None
    remaining = []
    for r in records:
        if r and r[0].upper() == b_id:
            target = r
        else:
            remaining.append(r)

    if not target:
        print(f"No retiring room booking found with ID: {b_id}")
        return

    print("\n--- Booking Found ---")
    print(f"Booking ID  : {target[0]}")
    print(f"Station     : {target[1]}")
    print(f"Guest Name  : {target[2]}")
    print(f"Mobile      : {target[3]}")
    print(f"Room        : {target[4]} ({target[5]})")
    print(f"Check-in    : {target[7]}")
    print(f"Total Bill  : Rs. {target[8]}")

    confirm = input("\nAre you sure you want to cancel this booking? (yes/no): ").strip().lower()
    if confirm in ["yes", "y"]:
        with open(ROOM_FILENAME, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(ROOM_HEADERS)
            writer.writerows(remaining)
        print(f"\nRoom booking with ID {b_id} cancelled successfully.")
        if target[3] != "N/A":
            print(f"[SMS Alert] Cancellation confirmation for Room Booking {b_id} sent to +91-{target[3]}")
    else:
        print("Room cancellation aborted.")


# ---------------- ADMIN & DIRECTORY FUNCTIONS ----------------

def show_all_records():
    """Display all train ticket records in an aligned tabular format."""
    print("\n" + "=" * 128)
    print(f"{'ALL BOOKED TRAIN TICKETS':^128}")
    print("=" * 128)
    records = read_records()
    if not records:
        print("No ticket records found in database.")
        return

    print(f"{'No.':<4} {'PNR':<6} {'Passenger':<16} {'Mobile':<12} {'Route':<22} {'Train':<24} {'Coach':<10} {'Seat':<6} {'Date':<12} {'Fare':<8}")
    print("-" * 128)
    for idx, r in enumerate(records, 1):
        route = f"{r[5]} -> {r[6]}"
        date_str = r[10] if len(r) > 10 else "N/A"
        fare_str = f"Rs.{r[11]}" if len(r) > 11 else "N/A"
        print(f"{idx:<4} {r[0]:<6} {r[1]:<16} {r[4]:<12} {route:<22} {r[7]:<24} {r[8]:<10} {r[9]:<6} {date_str:<12} {fare_str:<8}")
    print("=" * 128)


def show_all_room_records():
    """Display all retiring room bookings in an aligned tabular format."""
    print("\n" + "=" * 120)
    print(f"{'ALL RETIRING ROOM BOOKINGS':^120}")
    print("=" * 120)
    records = read_room_records()
    if not records:
        print("No retiring room bookings found in database.")
        return

    print(f"{'No.':<4} {'Booking ID':<12} {'Station':<15} {'Guest Name':<16} {'Mobile':<12} {'Room':<8} {'Room No':<9} {'Duration':<10} {'Check-in':<12} {'Bill':<8}")
    print("-" * 120)
    for idx, r in enumerate(records, 1):
        duration = f"{r[6]} hrs"
        print(f"{idx:<4} {r[0]:<12} {r[1]:<15} {r[2]:<16} {r[3]:<12} {r[4]:<8} {r[5]:<9} {duration:<10} {r[7]:<12} Rs.{r[8]:<8}")
    print("=" * 120)


def check_train_schedule():
    """Display current schedule for all trains in the fleet."""
    print("\n" + "=" * 75)
    print(f"{'TRAIN FLEET SCHEDULE':^75}")
    print("=" * 75)
    print(f"{'No.':<4} {'Train Name':<25} {'Departure':<14} {'Arrival':<14} {'Frequency':<12}")
    print("-" * 75)
    for idx, t in enumerate(TRAINS, 1):
        print(f"{idx:<4} {t['name']:<25} {t['departure']:<14} {t['arrival']:<14} {t['frequency']:<12}")
    print("=" * 75)


def check_locopilot_info():
    """Display loco pilot assignments for all trains."""
    print("\n" + "=" * 70)
    print(f"{'LOCO PILOTS DIRECTORY':^70}")
    print("=" * 70)
    print(f"{'Pilot ID':<12} {'Pilot Name':<22} {'Assigned Train':<28}")
    print("-" * 70)
    for t in TRAINS:
        print(f"{t['pilot_id']:<12} {t['pilot_name']:<22} {t['name']:<28}")
    print("=" * 70)


# ---------------- MENUS & NAVIGATION ----------------

def admin_menu():
    """Admin panel menu and options."""
    pin = input("Enter Admin PIN: ").strip()
    if pin not in ADMIN_PINS:
        print("Wrong PIN! Access denied.")
        return

    print("\nAccess Granted. Welcome, Admin!")
    while True:
        print("\n" + "=" * 35)
        print(f"{'ADMIN MENU':^35}")
        print("=" * 35)
        print("1. View all Train Tickets")
        print("2. Search Train Ticket (PNR / Mobile)")
        print("3. Cancel Train Ticket")
        print("4. View all Retiring Room Bookings")
        print("5. Search Retiring Room (ID / Mobile)")
        print("6. Cancel Retiring Room Booking")
        print("7. Check Train Schedule")
        print("8. Check Loco Pilot Directory")
        print("9. Back to Main Menu")
        print("=" * 35)

        ch = input("Enter choice (1-9): ").strip()
        if ch == "1":
            show_all_records()
        elif ch == "2":
            check_ticket()
        elif ch == "3":
            cancel_ticket()
        elif ch == "4":
            show_all_room_records()
        elif ch == "5":
            check_room_booking()
        elif ch == "6":
            cancel_room_booking()
        elif ch == "7":
            check_train_schedule()
        elif ch == "8":
            check_locopilot_info()
        elif ch == "9":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice! Please select 1 to 9.")


def user_menu():
    """User services menu and options."""
    while True:
        print("\n" + "=" * 35)
        print(f"{'USER MENU':^35}")
        print("=" * 35)
        print("1. Book Train Ticket")
        print("2. Check Train Ticket (PNR / Mobile)")
        print("3. Cancel Train Ticket")
        print("4. Book Retiring Room")
        print("5. Check Retiring Room (ID / Mobile)")
        print("6. Cancel Retiring Room")
        print("7. Back to Main Menu")
        print("=" * 35)

        ch = input("Enter choice (1-7): ").strip()
        if ch == "1":
            book_ticket()
        elif ch == "2":
            check_ticket()
        elif ch == "3":
            cancel_ticket()
        elif ch == "4":
            retiring_room()
        elif ch == "5":
            check_room_booking()
        elif ch == "6":
            cancel_room_booking()
        elif ch == "7":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice! Please select 1 to 7.")


# ---------------- MAIN APPLICATION ----------------

if __name__ == "__main__":
    init_file()
    init_room_file()
    print("\n" + "=" * 30)
    print(f"{'RAILDESK':^50}")
    print("=" * 30)

    while True:
        print("\n--- MAIN MENU ---")
        print("1. Admin Login")
        print("2. User Services")
        print("3. Exit")
        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == "1":
            admin_menu()
        elif choice == "2":
            user_menu()
        elif choice == "3":
            print("\nThank you for using the RailDesk. Have a safe journey!")
            break
        else:
            print("Invalid choice! Please select 1, 2, or 3.")
