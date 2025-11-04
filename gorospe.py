# Digital ID Generator Program
# Uses string manipulation, conditionals, loops, and functions

import os

FILENAME = "digital_ids.txt"


# --- Function to validate full name (no numbers allowed) ---
def valid_name(name):
    return name.replace(" ", "").isalpha()


# --- Function to generate unique ID ---
def generate_id(name, department, birth_year):
    # Get first 3 letters of the first name (uppercase)
    first_part = name.split()[0][:3].upper()
    # Get department uppercase
    dept_part = department.upper()
    # Get last 2 digits of the year
    year_part = str(birth_year)[-2:]
    # Combine into final ID
    return f"{first_part}-{dept_part}-{year_part}"


# --- Function to save ID to file ---
def save_id(id_code):
    with open(FILENAME, "a") as file:
        file.write(id_code + "\n")


# --- Function to display all generated IDs ---
def display_all_ids():
    if os.path.exists(FILENAME):
        print("\n--- All Generated Digital IDs ---")
        with open(FILENAME, "r") as file:
            for line in file:
                print(line.strip())
    else:
        print("\nNo IDs have been generated yet.")


# --- Main Program ---
def main():
    print("=== City Government Digital ID Generator ===")
    while True:
        full_name = input("Enter full name: ").title()

        # Input validation for name
        if not valid_name(full_name):
            print("❌ Invalid name. Please enter letters only.\n")
            continue

        department = input("Enter department (e.g., HR, IT, Finance): ").upper()

        try:
            birth_year = int(input("Enter birth year: "))
        except ValueError:
            print("❌ Invalid year. Please enter a valid number.\n")
            continue

        # Generate ID
        id_code = generate_id(full_name, department, birth_year)
        print(f"Generated ID: {id_code}")

        # Save to file
        save_id(id_code)

        # Ask to add another
        again = input("Save another? (Y/N): ").upper()
        if again != "Y":
            break

    print("\nAll IDs saved to digital_ids.txt")
    display_all_ids()


# Run the program
if __name__ == "__main__":
    main()
