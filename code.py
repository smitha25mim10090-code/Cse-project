from datetime import datetime
import time
import random

doctors = {
    "Dr. Smith": ["10:00 AM", "11:00 AM", "2:00 PM"],
    "Dr. Johnson": ["9:00 AM", "1:00 PM", "3:00 PM"],
    "Dr. Lee": ["10:30 AM", "12:00 PM", "4:00 PM"]
}

def main():
    # Ask user which doctor they want to visit
    print("Available doctors:")
    for doctor in doctors:
        print(f"- {doctor}")
    
    selected_doctor = input("Which doctor would you like to visit? ").strip()
    
    # Check if doctor is in list
    if selected_doctor not in doctors:
        print("Sorry, the selected doctor is not available.")
        return  # Exit the function if the doctor is not found
    
    # Show available slots for the selected doctor
    else:
        print(f"Available slots for {selected_doctor}:")
    for slot in doctors[selected_doctor]:
        print(f"- {slot}")
    
    requested_slot = input("Please enter the slot you want to book: ").strip()
    
    # Confirm availability of slot
    if requested_slot in doctors[selected_doctor]:
        # Remove slot to simulate booking
        doctors[selected_doctor].remove(requested_slot)
        # Generate token number
        token_number = random.randint(1000, 9999)
        print(f"Slot confirmed with {selected_doctor} at {requested_slot}. Your token number is {token_number}.")
    else:
        print(f"Sorry, the slot {requested_slot} is not available for {selected_doctor}.")

if __name__ == "__main__":
    main()
