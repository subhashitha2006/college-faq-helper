print("Hello! I am the college helper. Type bye to stop.")

while True:
    question = input("You: ").lower()

    if question == "bye":
        print("Bot: Goodbye!")
        break

    elif "library" in question:
        print("Bot: The library is open 8:30 am to 6:00 pm, Monday to Saturday.")

    elif "bus" in question:
        print("Bot: Apply for a bus pass at the transport office.")

    
    elif "exam" in question:
        print("Bot: Check your exam timetable on the college website.")

    elif "attendance" in question:
        print("Bot: You need at least 75% attendance to write the exam.")
    elif "hostel" in question:
        print("Bot: Please contact the hostel office for fee details.")
    else:
        print("Bot: I do not know. Please contact the office.")
    