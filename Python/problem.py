# Get user input
print("Enter a string containing digits and special characters separated by commas")
string = input("Enter a String: ")

# --- Task 1: Split string by commas ---
split_list = string.split(',')
print("\n[1] Split string by commas:")
print(split_list, '\n')

# --- Task 2: Reverse each substring ---
reversed_substrings = [sub[::-1] for sub in split_list]
print("[2] Reversed substrings:")
print(reversed_substrings, '\n')

# --- Task 3: Character frequencies (duplicates removed) ---
print("[3] Character Frequencies:")
seen = set()
for char in string:
    if char not in seen:
        print(f"'{char}' has Frequency {string.count(char)}")
        seen.add(char)
print()

# --- Task 4: Update digits (0-9 mapped to a-j) ---
def update_string(text):
    # Mapping dictionary for 0-9 to a-j
    digit_map = {
        '0': 'a', '1': 'b', '2': 'c', '3': 'd', '4': 'e',
        '5': 'f', '6': 'g', '7': 'h', '8': 'i', '9': 'j'
    }
    
    modified = []
    for char in text:
        if char.isdigit():
            modified.append(digit_map[char])
        else:
            modified.append(char)
            
    return "".join(modified)  # Join list into a clean string

modified_string = update_string(string)

# --- Task 5: Print modified string operations ---
print("[5] Modified String Operations:")
print("Original Modified:", modified_string.lstrip())
print("Reversed Modified:", modified_string[::-1])



