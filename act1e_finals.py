print ("===============================================")
print ("         PYTHON INTERACTIVE TUTORIAL           ")
print ("===============================================")

print("\n🧾 PRELIM LESSONS\n")
print("1. INTRODUCTION")
print("2. WHAT IS PROGRAMMING")
print("3. PYTHON PRINT SYNTAX")
print("4. PYTHON COMMENTS")
print("5. VARIABLES AND DATA TYPES")
print("6. ARITHMETIC OPERATORS")

print("\n📑 MIDTERM LESSONS\n")
print("7. INPUT FUNCTION")
print("8. F-STRING")
print("9. CONDITIONAL STATEMENT")

print("\n📖 FINAL LESSON\n")
print("10. LOOPING")

while True:
    print("\nEnter 0 to Stop\n")
    choose = int(input("Enter a number 1-10: "))
    print("")  # line break

    if choose == 0:
        break
    elif choose == 1:
        print("🧠 INTRODUCTION")
        print("""
Python is a popular programming language created by Guido van Rossum and released in 1991.
It is known for its simple syntax and readability, making it beginner-friendly and powerful.
Python is used in many fields such as:
- Web development (Django, Flask)
- Data Science (Pandas, NumPy)
- Machine Learning (TensorFlow, PyTorch)
- Automation and scripting
""")
    elif choose == 2:
        print("💡 WHAT IS PROGRAMMING")
        print("""
Programming is the process of writing instructions that a computer can follow to perform tasks.
It involves problem-solving, logic, and creativity.
Python is one of the easiest languages to start learning programming with.
Example:
    print("Hello, World!")
This simple command tells the computer to display text on the screen.
""")
    elif choose == 3:
        print("🖨️ PYTHON PRINT SYNTAX")
        print("""
The print() function is used to display output to the screen.
Syntax:
    print("Your message here")
Example:
    print("Welcome to Python!")
Output:
    Welcome to Python!
You can print numbers, text, or even combine variables in one print statement.
""")
    elif choose == 4:
        print("🗒️ PYTHON COMMENTS")
        print("""
Comments are used to explain code and make it more readable.
Python ignores comments — they do not affect how your program runs.
Single-line comment: starts with '#'
Example:
    # This is a single-line comment

Multi-line comments can be written using triple quotes:
    '''
    This is a
    multi-line comment
    '''
""")
    elif choose == 5:
        print("📦 VARIABLES AND DATA TYPES")
        print("""
A variable stores information that can be used and changed in a program.
Example:
    name = "Alice"
    age = 20
Data Types in Python:
- str (string): "Hello"
- int (integer): 25
- float (decimal number): 3.14
- bool (boolean): True or False
- list: [1, 2, 3]
You can print variables easily:
    print(name, age)
""")
    elif choose == 6:
        print("➗ ARITHMETIC OPERATORS")
        print("""
Arithmetic operators are used to perform mathematical operations.

Operator | Description | Example | Result
----------|--------------|----------|--------
+ | Addition | 5 + 3 | 8
- | Subtraction | 5 - 2 | 3
* | Multiplication | 4 * 2 | 8
/ | Division | 10 / 2 | 5.0
% | Modulus | 10 % 3 | 1 (remainder)
** | Exponent | 2 ** 3 | 8
// | Floor Division | 10 // 3 | 3

Example:
    x = 10
    y = 3
    print(x + y)
""")
    elif choose == 7:
        print("⌨️ INPUT FUNCTION")
        print("""
The input() function allows the user to type information during program execution.

Example:
    name = input("Enter your name: ")
    print("Hello, " + name)

Note:
- The value returned by input() is always a string.
- You can convert it to int or float if needed:
    age = int(input("Enter your age: "))
""")
    elif choose == 8:
        print("🧩 F-STRING")
        print("""
An f-string (formatted string literal) allows you to embed variables inside a string easily.

Example:
    name = "Alice"
    age = 20
    print(f"My name is {name} and I am {age} years old.")

Output:
    My name is Alice and I am 20 years old.

F-strings make your code cleaner and more readable compared to using '+' for concatenation.
""")
    elif choose == 9:
        print("🔀 CONDITIONAL STATEMENT")
        print("""
Conditional statements let your program make decisions.

Syntax:
    if condition:
        # code runs if condition is True
    elif another_condition:
        # code runs if this condition is True
    else:
        # code runs if all above are False

Example:
    age = 18
    if age >= 18:
        print("You are an adult.")
    else:
        print("You are a minor.")
""")
    elif choose == 10:
        print("🔁 LOOPING")
        print("""
Loops are used to repeat a block of code multiple times.

TYPES OF LOOPS:
1️⃣ FOR LOOP - Used to iterate through a sequence (like a list, string, or range).
Example:
    for i in range(5):
        print(i)
Output:
    0 1 2 3 4

2️⃣ WHILE LOOP - Repeats as long as a condition is True.
Example:
    x = 0
    while x < 5:
        print(x)
        x += 1
""")

print("\n🎯 QUIZ TIME!!!")
print("Answer these before 10 minutes!")

# QUIZ SECTION
questions = (
    "1. What is programming?: ",
    "2. How do you print text to the console in Python?: ",
    "3. How do you write a single-line comment in Python?: ",
    "4. What is a variable in Python?: ",
    "5. Which of the following are common Python data types?: ",
    "6. What does the + operator do in Python?: ",
    "7. How do you get input from a user in Python?: ",
    "8. What is an f-string in Python used for?: ",
    "9. How does an if statement work in Python?: ",
    "10. What is the difference between a for loop and a while loop?: "
)

options = (
    ("A. Writing instructions for a computer to perform tasks", "B. Drawing pictures on a screen", "C. Typing random words in a file", "D. Playing video games"),
    ("A. echo (Hello)", "B. print('Hello')", "C. console.log('Hello')", "D. say 'Hello'"),
    ("A. // This is a comment", "B. # This is a comment", "C. <!-- This is a comment -->", "D. /* This is a comment */"),
    ("A. A container that stores data values", "B. A function that prints data", "C. A type of loop", "D. A Python keyword"),
    ("A. String, Integer, Boolean", "B. Paragraph, Sentence, Word", "C. Number, Letter, Symbol", "D. List, File, Folder"),
    ("A. Multiplies two numbers", "B. Adds two numbers or concatenates strings", "C. Divides two numbers", "D. Subtracts two numbers"),
    ("A. input()", "B. scan()", "C. read()", "D. get()"),
    ("A. To format strings and include variables easily", "B. To create functions", "C. To comment code", "D. To declare variables"),
    ("A. It runs code repeatedly forever", "B. It checks a condition and runs code only if the condition is true", "C. It prints text to the screen", "D. It takes input from the user"),
    ("A. for loop runs a fixed number of times, while loop runs as long as a condition is true", "B. for loop only runs once, while loop runs twice", "C. for loop is used for input, while loop is used for output", "D. There is no difference")
)

answers = ("A", "B", "B", "A", "A", "B", "A", "A", "B", "A")
guesses = []
score = 0
question_num = 0

for question in questions:
    print("----------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A, B, C, D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("✅ CORRECT!")
    else:
        print("❌ INCORRECT!")
        print(f"The correct answer is {answers[question_num]}")
    question_num += 1

print("\n----------------------")
print("         RESULTS        ")
print("----------------------")

print("Answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()

print("Guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()

score = int(score / len(questions) * 100)
print(f"\nYour final score is: {score}% 🎉")
