# ----------------- HOTEL MANAGEMENT SYSTEM ------------------

class Customer:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

class Room:
    def __init__(self, number, room_type, price):
        self.number = number
        self.room_type = room_type
        self.price = price 
        self.available = True

class Booking:
    def __init__(self, booking_id, customer, room, days):
        self.booking_id = booking_id
        self.customer = customer
        self.room = room
        self.days = days
        self.bill = room.price * days
        self.status = "Active"

class Hotel:
    def __init__(self):
        self.rooms = [
            Room(101, "Single", 1000),
            Room(102, "Single", 1000),
            Room(201, "Double", 2000),
            Room(202, "Double", 2000),
            Room(301, "Deluxe", 3000)
        ]
        self.bookings = []

    def show_rooms(self):
        print("\n--- Available Rooms ---")
        for room in self.rooms:
            if room.available:
                status = "Available"
            else:
                status = "Booked"

            print(room.number, room.room_type, room.price, status)

    def book_room(self):
        #self.show_rooms()

        number = int(input("\nEnter room number: "))

        for room in self.rooms:
            if room.number == number:
                if room.available:
                    name = input("Enter name: ")
                    phone = input("Enter phone: ")
                    days = int(input("Enter number of days: "))

                    if days <= 0:
                        print("Invalid number of days!")
                        return

                    customer = Customer(name, phone)
                    booking_id = len(self.bookings) + 1

                    booking = Booking(booking_id, customer, room, days)

                    self.bookings.append(booking)
                    room.available = False

                    print("\nRoom booked successfully!")
                    print("Booking ID:", booking_id)
                    print("Total Bill: Rs.", booking.bill)
                    return
                else:
                    print("Room already booked!")
                    return

        print("Invalid room number!")

    def view_bookings(self):
        if len(self.bookings) == 0:
            print("No bookings available!")
            return

        for b in self.bookings:
            print("\nBooking ID:", b.booking_id)
            print("Customer:", b.customer.name)
            print("Phone:", b.customer.phone)
            print("Room:", b.room.number)
            print("Days:", b.days)
            print("Bill: Rs.", b.bill)
            print("Status:", b.status)

    def checkout(self):
        booking_id = int(input("Enter booking ID: "))

        for b in self.bookings:
            if b.booking_id == booking_id:
                if b.status == "Completed":
                    print("Already checked out!")
                    return

                print("Customer:", b.customer.name)
                print("Final Bill: Rs.", b.bill)

                b.room.available = True
                b.status = "Completed"

                print("Checkout successful!")
                return

        print("Booking not found!")

hotel = Hotel()

while True:
    print("\n===== HOTEL MANAGEMENT SYSTEM =====")
    print("1. Display Rooms")
    print("2. Book Room")
    print("3. View Bookings")
    print("4. Checkout")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        hotel.show_rooms()
    elif choice == "2":
        hotel.book_room()
    elif choice == "3":
        hotel.view_bookings()
    elif choice == "4":
        hotel.checkout()
    elif choice == "5":
        print("Thank you for visiting!")
        break
    else:
        print("Invalid choice!")

