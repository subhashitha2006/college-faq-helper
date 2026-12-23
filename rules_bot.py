
def get_answer(question):
    question = question.lower()

    if question == "bye":
        return "Goodbye!"

    elif "library" in question:
        return "The library is open 8:30 am to 6:00 pm, Monday to Saturday."

    elif "bus" in question:
        return "Apply for a bus pass at the transport office."

    elif "exam" in question:
        return "Check your exam timetable on the college website."

    elif "attendance" in question:
        return "You need at least 75% attendance to write the exam."
    
    elif "fees" in question:
        return "Please contact the accounts office for fee details."
    
    elif "scholarship" in question:
        return "Please contact the scholarship section for details."

    elif "holiday" in question:
        return "Check the college notice board for holiday announcements."

    elif "principal" in question:
        return "Please contact the college office to meet the principal."

    elif "hostel" in question:
        return "Please contact the hostel office for fee details."

    else:
        return "I do not know. Please contact the office."