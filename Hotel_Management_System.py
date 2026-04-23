# sarthak->Task 3 – Hotel Room Management System
# Scenario
# Design a hotel room management system that tracks room types, availability, and check‑in/check‑out operations.
# OOP‑Covered
# Classes and objects, encapsulation, composition, method‑level behavior
# Instructions
# Create classes:
# Room (with roomNo, type (e.g., “Standard”, “Deluxe”), price, and isAvailable).
# Hotel which contains a list of Room objects.
# In Hotel:
# Implement methods like bookRoom(roomNo), checkOutRoom(roomNo), getAvailableRooms().
# In main:
# Create a Hotel with multiple Room objects.
# Book and check out some rooms.
# Print available rooms and show state changes.


class Room:
    def __init__(self, room_no, types, price):
        self.__roomNo = room_no
        self.__price = price
        self.__is_available = True
        self.__type = types

    @property
    def room_no(self):
        return self.__roomNo
    
    @property
    def room_type(self):
        return self.__type

    @property
    def price(self):
        return self.__price

    @property
    def is_available(self):
        return self.__is_available


    def book(self):
        if self.__is_available:
            self.__is_available = False
            return f"Your {self.room_type} type room number {self.room_no} is booked successfully."
        else:
            return f"Your {self.room_type} and {self.room_no} is not available. It is already booked by someone else."

    def checkout(self):
        if not self.__is_available:
            self.__is_available = True
            return f"Your {self.room_type} type room number {self.room_no} is checkout successfully."
        else:
            return f"Your {self.room_type} room {self.room_no} is available. It is already checkout by someone else."


class Hotel:
    def __init__(self):
        self.rooms = []

    def add_room(self, room):
        self.rooms.append(room)

    def book_room(self, room_no):
        for room in self.rooms:
            if room.room_no == room_no:
                print(room.book())
                return
        print("Room not found. This room is not available.")

    def check_out_room(self, room_no):
        for room in self.rooms:
            if room.room_no == room_no:
                print(room.checkout())
                return
        print("Room not found. This room is not available.")

    def get_available_rooms(self):
        print("\nAvailable Rooms:")
        for room in self.rooms:
            if room.is_available:
                print(f"Room Number {room.room_no} of {room.room_type} type is available in {room.price}")


# here hotel is adding the rooms in their hotel room available list.
hotel = Hotel()
hotel.add_room(Room(1, "Standard", 2000))
hotel.add_room(Room(2, "Deluxe", 5000))
hotel.add_room(Room(3, "Standard", 2000))

# checking the available rooms
hotel.get_available_rooms()

# booking rooms of the hotel
hotel.book_room(1)
hotel.book_room(2)

#checking out the room
hotel.check_out_room(1)
hotel.get_available_rooms()
