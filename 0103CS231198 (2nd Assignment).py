Name: Karan Jaisinghani
Enrollment: 0103CS231198
Batch: 6(MTF)
Batch Time: 12:10 PM

students = {}       
logged_user = ''     
logged = False    


def register():
    print("Student Registration")
    username = input("Enter username: ")
    if username in students:
        print("Username already exists. Try another.")
        return

    password = input("Enter password: ")
    name = input("Enter full name: ")
    age = int(input("Enter age: "))
    gender = input("Enter gender: ")
    email = input("Enter email: ")
    phone = int(input("Enter phone number: "))
    branch = input("Enter branch: ")
    course = input("Enter course name: ")
    year = int(input("Enter year: "))
    roll_no = int(input("Enter roll number: "))

    students[username] = {"password": password,  "name": name,"age": age, "gender": gender, "email": email, "phone": phone,"branch": branch,"course": course,"year": year,"roll_no": roll_no  }
    print("Registration successful!")

def login():
    global logged, logged_user
    print("Student Login")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in students and students[username]["password"] == password:
        logged = True
        logged_user = username
        print("Welcome! You are now logged in")
    else:
        print("Invalid username or password")

def show_profile():
    if not logged:
        print("Please login first!")
        return

    print("Student Profile")
    user = students[logged_user]
    for key, value in user.items():
        if key != "password":
            print(f"{key}: {value}")
    print()

def update_profile():
    if not logged:
        print("Please login first!")
        return

    user = students[logged_user]
    print("Update Profile")
    for key in user:
        if key != "password":
            new_value = input(f"Update {key} ({user[key]}): ")
            if new_value.strip() != '':
                user[key] = new_value

    print("Profile updated successfully!")


def logout():
    global logged, logged_user
    if not logged:
        print("You are not logged in.")
        return
    logged = False
    print("Logged Out.")
    logged_user = ''


def terminate():
    print("End")
    exit()


def main():
    while True:
        print("Welcome to LNCT")
        response = input('''
Choose an option:
1. Registration
2. Login
3. Show Profile
4. Update Profile
5. Logout
6. Main Menu
7. Exit

Select option (1/2/3/4/5/6/7): ''')

        if response == '1':
            register()
        elif response == '2':
            login()
        elif response == '3':
            show_profile()
        elif response == '4':
            update_profile()
        elif response == '5':
            logout()
        elif response == '6':
            main()
        elif response == '7':
            terminate()
        else:
            print("Invalid Choice, Please select correct option")

main()
