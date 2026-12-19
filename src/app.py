# FixTrack - Campus Maintenance System

print("================================")
print("       WELCOME TO FIXTRACK")
print("================================")

print("Campus Maintenance and Fault Reporting System")

print("\n1. Report a Maintenance Issue")
print("2. View Complaint Categories")
print("3. Exit")

choice = input("\nEnter your choice: ")

if choice == "1":
    print("\nComplaint Registration")
    name = input("Enter your name: ")
    location = input("Enter the location: ")
    issue = input("Enter the problem: ")

    print("\nComplaint submitted successfully!")
    print("Student Name:", name)
    print("Location:", location)
    print("Problem:", issue)

elif choice == "2":
    print("\nComplaint Categories")
    print("1. Electrical")
    print("2. Plumbing")
    print("3. Computer")
    print("4. Furniture")

elif choice == "3":
    print("Thank you for using FixTrack!")

else:
    print("Invalid choice!")
