
# Classmate class with attributes and method
class Classmate:
    def __init__(self, first_name, last_name, section, favorite_subject):
        self.first_name = first_name             # Student's first name
        self.last_name = last_name               # Student's last name
        self.section = section                   # Their class section
        self.favorite_subject = favorite_subject # Their favorite subject

    # Full name helper property
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    # introduce() method — prints a proper introduction
    def introduce(self):
        print(f"Hi! I am {self.full_name} from {self.section}. My favorite subject is {self.favorite_subject}.")


# List of classmates
classmates = [
    Classmate("Sarveen", "Gill",    "Ruby", "Mathematics"),
    Classmate("Sasha",   "Ignacio", "Ruby", "PE"),
    Classmate("Enya",    "Flores",  "Ruby", "English"),
    Classmate("Nicolle", "Tomas",   "Ruby", "Social Studies"),
    Classmate("Calev",   "Mendez",  "Ruby", "ICT"),
]


# Loop
print("=" * 50)
print("         🌸 My Classmates 🌸")
print("=" * 50)

for classmate in classmates:
    classmate.introduce()
    print("=" * 50)


# Allow user to add a new classmate

# choices for section and subject
sections = ["Ruby", "Emerald", "Topaz"]
subjects = ["Mathematics", "English", "Science", "Filipino",
            "Social Studies", "Music", "PE", "ICT", "TLE", "CAT"]

print("\nAdd a new classmate!")

# First and last name input
first_name = input("Enter first name: ").strip()
last_name  = input("Enter last name: ").strip()

# Section 
print("Sections: " + ", ".join(f"{i+1}. {s}" for i, s in enumerate(sections)))
while True:
    section_input = input("Choose section (1-3): ").strip()
    if section_input in ["1", "2", "3"]:
        section = sections[int(section_input) - 1]
        break
    print("Invalid choice. Please enter 1, 2, or 3.")

# Favorite subject 
print("Subjects: " + ", ".join(f"{i+1}. {s}" for i, s in enumerate(subjects)))
while True:
    subject_input = input("Choose favorite subject (1-10): ").strip()
    if subject_input.isdigit() and 1 <= int(subject_input) <= 10:
        favorite_subject = subjects[int(subject_input) - 1]
        break
    print("Invalid choice. Please enter a number from 1 to 10.")

# Create new Classmate object and add to list
new_classmate = Classmate(first_name, last_name, section, favorite_subject)
classmates.append(new_classmate)

print("\n" + "=" * 50)
print("       ✨ Updated Classmate List ✨")
print("=" * 50)

for classmate in classmates:
    classmate.introduce()

print("=" * 50)

