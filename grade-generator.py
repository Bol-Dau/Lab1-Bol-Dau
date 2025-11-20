#!/bin/python3

import re
# Create different lists that will be used to store and track useful information

FA = []
FA_weights = []
FA_Assignments = []
SA = []
WEIGHT_FA = []
SA_WEIGHT = []


class Assignment:
    """This is the assignment class that will be used to achieve the logic for grading
    """
    def __init__(self, name, categ, grade, weight):
        self.name = name
        self.categ = categ
        self.grade = grade
        self.weight = weight

    def fa_weigh_assign(self):
        """This is the first method that will be used to calculate the weighed grade for the
        formative assignments
        """
        weigh = (self.grade/100) * self.weight
        weigh = round(weigh, 2)
        FA.append(weigh)
        return FA

    def sa_weigh_assign(self):
        """This is the second method that will be used to calculate the weighed grade for the
        summative assignments
        """
        weigh = (self.grade/100) * self.weight
        weigh = round(weigh, 2)
        SA.append(weigh)
        return SA

    def total_fa(self):
        """This is the third method that will be used to calculate the total grade in
        formative assignments
        """
        # weigh = (self.grade/100) * self.weight
        # FA.append(weigh)
        total_grade_fa = sum(FA)
        return total_grade_fa

    def total_sa(self):
        """This is the fourth method that will be used to calculate the total grade in
        summative assignments
        """
        total_grade_sa = sum(SA)
        return total_grade_sa

    def total_grade(self):
        """This is the fifth method that will be used to calculate the total grade in
        all assignments
        """
        total_assign_grade = sum(FA) + sum(SA)
        total_assign_grade = round(total_assign_grade, 2)
        return total_assign_grade

    def gpa(self):
        """This is the sixth method that will be used to calculate the gpa of
        student
        """
        gpa = ((sum(FA)+ sum(SA))/100) * 5.0
        gpa = round(gpa, 4)
        return gpa


# Create the grades.csv file where different assignments will be written in
with open("grades.csv", "a", encoding="utf-8") as file:
    file.write("Assignment, Category, Grade, Weight")

print("""
==============================================
   WELCOME TO THE GRADE GENERATOR CALCULATOR
==============================================
----------------------------------------------
Easily know your GPA before your transcitp is
realised by the academic admin.
----------------------------------------------
Please note that inorder to get your GPA,
Formative total weigth must be 60 and
Summative total weight must be 40
----------------------------------------------
Hope your GPA score doesn't disapoint.
""")
while True:
# --------------Pompt the user for assignment category-------------------
    while True:
        assign_categ = input("Enter the your assignment category you wish to add (FA/SA): ")
        """
        Validate assignment category, ensuring that its not empty, should only contain letters, and must be either FA or SA.
        """
        assign_categ = assign_categ.upper()
        if not assign_categ:
            print("Assignment category cannot be empty")
            continue
        if not assign_categ.isalpha():
            print("Invalid input: Use only letters")
            continue
        if not assign_categ == "FA" and not assign_categ == "SA":
            print("Assignment category should be either FA or SA")
            continue
        if assign_categ == "FA" and sum(WEIGHT_FA) >= 60: # If the total weight for entered FA assignments has reached 60, then prevent them from adding another FA assignment
            print(f"Your Formative total weight must be 60\nCurrent Formative weight: {sum(WEIGHT_FA)}\nChoose another assignment category")
            continue
        if assign_categ == "SA" and sum(SA_WEIGHT) >= 40: # If the total weight for entered SA assignments has reached 40, then prevent them from adding another SA assignment
            print(f"Your Summative total weight must be 60\nCurrent Summative weight: {sum(WEIGHT_FA)}\nChoose another assignment category")
            continue
        print(f"""
============================================
Requirment           |   Input
============================================
Assignment Category  | {assign_categ}
--------------------------------------------
Assignmet Name       |   ____________
--------------------------------------------
Assignment Grade     |   ____________
--------------------------------------------
Assignment Weight    |   ____________
--------------------------------------------
""")

        break

# -----------------Pompt the user for assignment name--------------------
    while True:
        assign_name = input("Enter the name of the assignment you wish to add: ")
        """
        Validate teh assignemtn name, ensuring that its not empty, contains letters, and hyphen character
        """
        pattern = r"^[A-Za-z-]+$"
        if not assign_name:
            print("Assignment name cannot be empty")
            continue
        if not re.fullmatch(r"[A-Za-z][A-Za-z- ]*", assign_name):
            print("Invalid input: Assignment name should only contain letters")
            continue
        print(f"""============================================
Requirment           |   Input
============================================
Assignment Category  | {assign_categ}
--------------------------------------------
Assignmet Name       | {assign_name}
--------------------------------------------
Assignment Grade     |   ____________
--------------------------------------------
Assignment Weight    |   ____________
--------------------------------------------
""")
        break


    if assign_categ == "FA":
# -----------------Pompt the user for assignment grade-------------------
        while True:
            assign_grade = input(f"Enter the grade you got in {assign_name}: ")
            """
            Validate the grade entered such that its not empty, contains only digits, and its in the range of 0-100
            """
            if not assign_grade:
                print("Assignment grade cannot be empty")
                continue
            if not assign_grade.isdigit():
                print("Invalid input: Use only digiits")
                continue
            assign_grade = int(assign_grade)
            if not 0 <= assign_grade <= 100:
                print("Grade out of range")
                continue
            print(f"""
============================================
Requirment           |   Input
============================================
Assignment Category  | {assign_categ}
--------------------------------------------
Assignmet Name       | {assign_name}
--------------------------------------------
Assignment Grade     | {assign_grade}
--------------------------------------------
Assignment Weight    |   ____________
--------------------------------------------
""")
            break

# -----------------Pompt the user for assignment weight------------------
        while True:
            assign_weight = input(f"Enter the weight of {assign_name}: ")
            """
            Validate the weight entered such that its not empty, only contains digits, and all the total weight including the new weight doesn't go beyond 60
            """
            if not assign_weight:
                print("Assignment weight cannot be empty")
                continue
            if assign_weight.upper() == "X":
                print("Exiting. Goodbye!")
                exit(1)
            if not assign_weight.isdigit():
                print("Invalid input: Use only digiits")
                continue
            assign_weight = int(assign_weight)
            # Track the FA assignment with the highest weight for resubmission
            if assign_weight > sum(FA_weights):
                FA_Assignments.clear()
                FA_Assignments.append(assign_name)
                FA_weights.clear()
                FA_weights.append(assign_weight)
                print(f"Current assignment weight we have: {FA_weights}")
                print(f"Current assignment we have: {FA_Assignments}")
            elif assign_weight == sum(FA_weights):
                FA_Assignments.append(assign_name)
                FA_weights.clear()
                FA_weights.append(assign_weight)
                print(f"Current assignment weight we have: {FA_weights}")
                print(f"Current assignment we have: {FA_Assignments}")

            if sum(WEIGHT_FA) + assign_weight > 60:
                print("--------------------------------------------------")
                print("Your total Formative can't be more than 60")
                print(f"Current Formative total weight: {sum(WEIGHT_FA)}")
                print("In order to exit the loop, enter X\n")
                continue

            print(f"""============================================
Requirment           |   Input
============================================
Assignment Category  | {assign_categ}
--------------------------------------------
Assignmet Name       | {assign_name}
--------------------------------------------
Assignment Grade     | {assign_grade}
--------------------------------------------
Assignment Weight    | {assign_weight}
--------------------------------------------
""")
            WEIGHT_FA.append(assign_weight)

            assign = Assignment(assign_name, assign_categ, assign_grade, assign_weight)

            forma_assign_weight = assign.fa_weigh_assign()
            total_forma_assign = assign.total_fa()


            break

    if assign_categ.upper() == "SA":
# -----------------Pompt the user for assignment grade-------------------
        while True:
            assign_grade = input(f"Enter the grade you got in {assign_name}): ")
            """
            Validate the grade entered such that its not empty, contains only digits, and its in the range of 0-100
            """
            if not assign_grade:
                print("Assignment grade cannot be empty")
                continue
            if not assign_grade.isdigit():
                print("Invalid input: Use only digiits")
                continue
            assign_grade = int(assign_grade)
            if not 0 <= assign_grade <= 100:
                print("Grade out of range")
                continue
            print(f"""
============================================
Requirment           |   Input
============================================
Assignment Category  | {assign_categ}
--------------------------------------------
Assignmet Name       | {assign_name}
--------------------------------------------
Assignment Grade     | {assign_grade}
--------------------------------------------
Assignment Weight    |   ____________
--------------------------------------------
""")
            break

# -----------------Pompt the user for assignment weight------------------
        while True:
            # Prompting the user for the weight of the assignment
            assign_weight = input(f"Enter the weight of {assign_name}: ")
            """
            Validate the weight entered such that its not empty, only contains digits, and all the total weight including the new weight doesn't go beyond 40
            """
            if not assign_weight:
                print("Assignment weight cannot be empty")
                continue
            if assign_weight.upper() == "X":
                print("Exiting. Goodbye!")
                exit(1)

            if not assign_weight.isdigit():
                print("Invalid input: Use only digiits")
                continue
            assign_weight = int(assign_weight)

            if sum(SA_WEIGHT) + assign_weight > 40:
                print("-----------------------------------------------")
                print("Your total summative can't be more than 40")
                print(f"Current Summatiev total weight: {sum(SA_WEIGHT)}")
                print("In order to exit the loop, enter X")
                continue
            SA_WEIGHT.append(assign_weight)
            print(f"""============================================
Requirment           |   Input
============================================
Assignment Category  | {assign_categ}
--------------------------------------------
Assignmet Name       | {assign_name}
--------------------------------------------
Assignment Grade     | {assign_grade}
--------------------------------------------
Assignment Weight    | {assign_weight}
--------------------------------------------
""")


            assign = Assignment(assign_name, assign_categ, assign_grade, assign_weight)
            summa_weig_assig = assign.sa_weigh_assign() 
            total_summa_assign = assign.total_sa()
            break

            ##########################################################################################################################

    total_grades = assign.total_grade() # get the user's total grade
    user_gpa = assign.gpa()  # get the user's gpa score

    forma_pass_mark = sum(WEIGHT_FA)/2
    summa_pass_mark = sum(SA_WEIGHT)/2

    # Get the user's status
    if sum(FA) >= forma_pass_mark and sum(SA) >= summa_pass_mark:
        STATUS = "Pass"
    else:
        STATUS = "Fail"



    with open("grades.csv", "a", encoding="utf-8") as file:
        file.write(f"\n{assign_name}, {assign_categ}, {assign_grade}, {assign_weight}")

    if ( sum(WEIGHT_FA) == 60 and sum(SA_WEIGHT) == 40):
        if sum(FA) >= forma_pass_mark and sum(SA) >= summa_pass_mark:
            STATUS = "Pass"
            resubmission = "None"
        else:
            STATUS = "Fail"
            resubmission = ", ".join(FA_Assignments)
        results = f"""
---RESULTS---
Total Formative: {total_forma_assign} / {sum(WEIGHT_FA)}
Total Summative: {total_summa_assign} / {sum(SA_WEIGHT)}
Total Grade: {total_grades} / {sum(WEIGHT_FA)+sum(SA_WEIGHT)}
GPA: {user_gpa}
Status: {STATUS}
Resubmission: {resubmission}
"""
        print(results)
        print("Exititng: Goodbey")
        exit(1)

    while True:
        quest = input("Do you whish to add another assignment? (y/n): ")
        if not quest or not quest.lower() == "y" and not quest.lower() == "n":
            print("Invalid input")
            continue
        if (quest == "n") and (not FA or not SA):
            print("You have to enter one assignment for both FA and SA: Enter y to add another assignment")
            continue
        break


    if quest == "y":
        continue


    if quest.lower() == "n":

        if sum(FA) >= forma_pass_mark and sum(SA) >= summa_pass_mark:
            STATUS = "Pass"
            resubmission = "None"
        else:
            STATUS = "Fail"
            resubmission = ", ".join(FA_Assignments)
        results = f"""
---RESULTS---
Total Formative: {total_forma_assign} / {sum(WEIGHT_FA)}
Total Summative: {total_summa_assign} / {sum(SA_WEIGHT)}
Total Grade: {total_grades} / {sum(WEIGHT_FA)+sum(SA_WEIGHT)}
GPA: {user_gpa}
Status: {STATUS}
Resubmission: {resubmission}
"""
        print(results)

        print("Exititng: Goodbey")
        break

