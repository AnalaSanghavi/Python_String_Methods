# Python String Methods – Practice Tasks

# Section 1: Case Conversion
print("python programming".upper())                 # Task 1
print("PYTHON FULL STACK".lower())                  # Task 2
print("python is easy".capitalize())                # Task 3
print("python full stack developer".title())        # Task 4
print("PyThOn PrOgRaMmInG".swapcase())              # Task 5


# Section 2: Whitespace Removal
print(" Python ".strip())                           # Task 6
print(" Python ".lstrip())                          # Task 7
print(" Python ".rstrip())                          # Task 8
print("***Python***".strip("*"))                    # Task 9
print("####Welcome".lstrip("#"))                    # Task 10


# Section 3: Searching
print("Programming".find("o"))                      # Task 11
print("banana".rfind("a"))                          # Task 12
print("Engineering".find("g"))                      # Task 13
print("Programming".rfind("n"))                     # Task 14
print("banana".count("a"))                          # Task 15
print("Python Full Stack Developer".count(" "))     # Task 16
print("Python Full Stack Developer".find("Stack"))  # Task 17
print("abracadabra".rfind("a"))                     # Task 18
print("This is Python and this is easy".count("is"))# Task 19
print("I love Python Programming".find("Python"))   # Task 20


# Section 4: Replacing
print("I like Java".replace("Java", "Python"))      # Task 21
print("Python Full Stack".replace(" ", "_"))        # Task 22
print("Apple,Banana,Mango".replace(",", ";"))       # Task 23
print("Year is 2025".replace("2025", "2026"))       # Task 24
print("banana".replace("a", "@"))                   # Task 25


# Section 5: Splitting and Joining
print("Python Full Stack Developer".split())        # Task 26
print("Apple,Banana,Grapes,Mango".split(","))       # Task 27
print("10-20-30-40".split("-"))                     # Task 28

words = ["Python", "is", "easy"]
print(" ".join(words))                              # Task 29

languages = ["HTML", "CSS", "JavaScript"]
print(",".join(languages))                          # Task 30

print("-".join("Python"))                           # Task 31

sentence = "Python is easy to learn"
print(len(sentence.split()))                         # Task 32

sentence = "Python Full Stack Developer"
print("_".join(sentence.split()))                   # Task 33


# Section 6: Boolean Methods
print("Python".isalpha())                           # Task 34
print("123456".isdigit())                           # Task 35
print("Python123".isalnum())                        # Task 36
print("python".islower())                           # Task 37
print("PYTHON".isupper())                           # Task 38
print("Python123!".isalnum())                       # Task 39
print("2026".isdigit())                             # Task 40
print("python programming".isalpha())               # Task 41
print("HELLO".islower())                            # Task 42
print("Hello123".isalpha())                         # Task 43


# Section 7: Prefix and Suffix
print("https://google.com".startswith("https"))     # Task 44
print("python.py".endswith(".py"))                  # Task 45
print("student@gmail.com".endswith(".com"))         # Task 46
print("Programming".startswith("Pro"))              # Task 47
print("notes.pdf".endswith(".txt"))                 # Task 48


# Section 8: format()
name = "Rahul"
age = 22
print("My name is {} and I am {} years old.".format(name, age))  # Task 49

item = "Laptop"
price = 55000
print("The price of {} is {}.".format(item, price))              # Task 50


# Bonus Challenge 1
text = "python is easy"
print(text.upper().replace(" ", "_"))
print("Words:", len(text.split()))


# Bonus Challenge 2
website = input("Enter a website: ")
print(website.startswith("https") and website.endswith(".com"))


# Bonus Challenge 3
names = "rahul,priya,anil"
name_list = names.split(",")
title_names = [name.title() for name in name_list]
print(" | ".join(title_names))


# Bonus Challenge 4
text = input("Enter a string: ")
vowels = sum(text.lower().count(vowel) for vowel in "aeiou")
print("Number of vowels:", vowels)


# Bonus Challenge 5
sentence = input("Enter a sentence: ")

print("Uppercase:", sentence.upper())
print("Lowercase:", sentence.lower())
print("Title case:", sentence.title())
print("Number of words:", len(sentence.split()))
print("Contains only alphabets:", sentence.isalpha())
print("Starts with capital letter:", sentence[:1].isupper())