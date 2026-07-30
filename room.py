bookings = [
    {"guest_name": "Alice", "room_type": "Deluxe", "nights": 3, "cost_per_night": 150},
    {"guest_name": "Bob", "room_type": "Standard", "nights": 5, "cost_per_night": 80},
    {"guest_name": "Charlie", "room_type": "Deluxe", "nights": 2, "cost_per_night": 150},
    {"guest_name": "Diana", "room_type": "Suite", "nights": 4, "cost_per_night": 300},
]
total_revenue = 0
room_type_counts = {}
for booking in bookings:
    booking["total_bill"] = booking["nights"] * booking["cost_per_night"]
    total_revenue += booking["total_bill"]
    room_type = booking["room_type"]
    room_type_counts[room_type] = room_type_counts.get(room_type, 0) + 1
highest_bill_guest = max(bookings, key=lambda x: x["total_bill"])
sorted_bookings = sorted(bookings, key=lambda x: x["total_bill"], reverse=True)
print("--- Hotel Booking Reports ---")
print("\nAll Bookings with Total Bills:")
for b in bookings:
    print(f"Guest: {b['guest_name']}, Room: {b['room_type']}, Total Bill: ${b['total_bill']}")
print(f"\nGuest with Highest Bill: {highest_bill_guest['guest_name']} (${highest_bill_guest['total_bill']})")
print("\nBookings Count by Room Type:")
for r_type, count in room_type_counts.items():
    print(f"- {r_type}: {count}")
print(f"\nTotal Hotel Revenue: ${total_revenue}")
print("\nBookings Sorted by Total Bill (Highest First):")
for b in sorted_bookings:
    print(f"Guest: {b['guest_name']} -> Total Bill: ${b['total_bill']}")
