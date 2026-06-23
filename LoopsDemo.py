# ==============================
# FUNCTION: Grade Calculation
# ==============================
def get_grade(marks):
    # CONDITIONAL STATEMENTS
    if marks >= 90:
        return "A Grade"
    elif marks >= 75:
        return "B Grade"
    elif marks >= 60:
        return "C Grade"
    else:
        return "Fail"


# ==============================
# FUNCTION: Process using FOR LOOP
# ==============================
def process_with_for_loop(students):
    print("\n--- Processing using FOR LOOP ---")
    
    # FOR EACH LOOP (Python style iteration)
    for student in students:
        print("Name:", student["name"], "| Marks:", student["marks"])


# ==============================
# FUNCTION: Process using WHILE LOOP
# ==============================
def process_with_while_loop(students):
    print("\n--- Processing using WHILE LOOP ---")
    
    i = 0  # initialization
    
    # WHILE LOOP
    while i < len(students):
        student = students[i]
        print("Name:", student["name"], "| Marks:", student["marks"])
        
        i += 1  # increment (very important to avoid infinite loop)


# ==============================
# FUNCTION: Detailed Processing (FOR + IF + FUNCTION CALL)
# ==============================
def process_detailed(students):
    print("\n--- Detailed Processing (Grades) ---")
    
    # FOR LOOP (for-each style)
    for student in students:
        
        name = student["name"]
        marks = student["marks"]
        
        # FUNCTION CALL + CONDITIONAL LOGIC inside function
        grade = get_grade(marks)
        
        print("Name:", name)
        print("Marks:", marks)
        print("Grade:", grade)
        print("------------------")


# ==============================
# MAIN PROGRAM
# ==============================

students_list = [
    {"name": "Priyanka", "marks": 85},
    {"name": "Rahul", "marks": 92},
    {"name": "Asha", "marks": 67},
    {"name": "John", "marks": 45}
]

# CALLING FUNCTIONS
process_with_for_loop(students_list)
process_with_while_loop(students_list)
process_detailed(students_list)