python_questions = [
    {
        "question": "What is the correct file extension for Python files?",
        "options": [".pyth", ".pt", ".py", ".python"],
        "answer": ".py",
        "explanation": "Python source code files use the .py extension."
    },
    {
        "question": "Which of the following is a mutable data type in Python?",
        "options": ["tuple", "list", "string", "int"],
        "answer": "list",
        "explanation": "A list is mutable, meaning its elements can be changed, added, or removed after creation, unlike tuples, strings, and integers."
    },
    {
        "question": "What is the output of type(5) in Python?",
        "options": ["<class 'str'>", "<class 'int'>", "<class 'float'>", "<class 'bool'>"],
        "answer": "<class 'int'>",
        "explanation": "5 is a whole number without a decimal point, so Python treats it as an integer (<class 'int'>)."
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "def", "function", "lambda"],
        "answer": "def",
        "explanation": "Python uses the 'def' keyword followed by the function name and parentheses to define a named function."
    },
    {
        "question": "What does the len() function do?",
        "options": ["Returns the length of an object", "Deletes an object", "Converts text to lowercase", "Returns the largest value"],
        "answer": "Returns the length of an object",
        "explanation": "The built-in len() function returns the number of items in sequences or collections like strings, lists, tuples, and dictionaries."
    },
    {
        "question": "Which operator is used for exponentiation in Python?",
        "options": ["^", "**", "//", "%"],
        "answer": "**",
        "explanation": "In Python, '**' raises a number to a power (for example, 2 ** 3 equals 8), whereas '^' is bitwise XOR."
    },
    {
        "question": "What is the result of 7 // 2 in Python?",
        "options": ["3.5", "3", "4", "3.0"],
        "answer": "3",
        "explanation": "The '//' operator performs floor division, dividing 7 by 2 and rounding down to the nearest whole number (3)."
    },
    {
        "question": "Which function is used to take input from the user?",
        "options": ["input()", "get()", "scan()", "read()"],
        "answer": "input()",
        "explanation": "The built-in input() function pauses execution, reads a line typed by the user, and returns it as a string."
    },
    {
        "question": "Which string method converts all characters to lowercase?",
        "options": ["lower()", "toLowerCase()", "lowercase()", "small()"],
        "answer": "lower()",
        "explanation": "In Python, str.lower() returns a new string with all uppercase characters converted to lowercase."
    },
    {
        "question": "What is the correct way to create a tuple with a single element?",
        "options": ["(5)", "(5,)", "[5]", "{5}"],
        "answer": "(5,)",
        "explanation": "A trailing comma is required to distinguish a single-element tuple (5,) from an integer inside parentheses (5)."
    },
    {
        "question": "Which data structure does not allow duplicate elements?",
        "options": ["list", "tuple", "set", "dictionary"],
        "answer": "set",
        "explanation": "A Python set stores only unique items and automatically discards duplicate values."
    },
    {
        "question": "How do you access the value of key name in a dictionary called person?",
        "options": ["person.name", "person[\"name\"]", "person->name", "person(name)"],
        "answer": "person[\"name\"]",
        "explanation": "Dictionary values are accessed using square brackets with the key name, such as person[\"name\"]."
    },
    {
        "question": "What range does range(5) generate?",
        "options": ["1 to 5", "0 to 4", "0 to 5", "1 to 4"],
        "answer": "0 to 4",
        "explanation": "range(5) starts at 0 by default and stops before 5, yielding 0, 1, 2, 3, and 4."
    },
    {
        "question": "Which loop is used when the number of iterations is known in advance?",
        "options": ["while loop", "for loop", "do-while loop", "nested loop"],
        "answer": "for loop",
        "explanation": "A for loop iterates over a fixed sequence or range, making it ideal when the iteration count is known."
    },
    {
        "question": "What is the output of \"5\" + \"5\" in Python?",
        "options": ["10", "\"55\"", "Error", "5.5"],
        "answer": "\"55\"",
        "explanation": "The + operator concatenates strings rather than adding numbers, so \"5\" + \"5\" produces \"55\"."
    },
    {
        "question": "Which statement is used to exit a loop prematurely?",
        "options": ["exit", "stop", "break", "return"],
        "answer": "break",
        "explanation": "The break statement immediately terminates the nearest enclosing loop."
    },
    {
        "question": "Which statement skips the current iteration and continues with the next one?",
        "options": ["skip", "continue", "pass", "next"],
        "answer": "continue",
        "explanation": "The continue statement jumps directly to the next iteration of the loop without executing remaining statements in the current iteration."
    },
    {
        "question": "What does the pass statement do in Python?",
        "options": ["Terminates the program", "Does nothing and acts as a placeholder", "Skips to the next iteration", "Raises an exception"],
        "answer": "Does nothing and acts as a placeholder",
        "explanation": "pass is a null operation used as a syntactic placeholder where a statement is required."
    },
    {
        "question": "Which keyword is used to handle exceptions in Python?",
        "options": ["catch", "except", "error", "rescue"],
        "answer": "except",
        "explanation": "Python handles errors raised inside a try block using one or more except blocks."
    },
    {
        "question": "Which block always executes whether an exception occurs or not?",
        "options": ["try", "except", "finally", "raise"],
        "answer": "finally",
        "explanation": "The finally block always runs after try/except, making it useful for cleanup actions like closing files."
    },
    {
        "question": "Which function is used to open a file in Python?",
        "options": ["file()", "open()", "read()", "access()"],
        "answer": "open()",
        "explanation": "The built-in open() function opens a file and returns a file object for reading or writing."
    },
    {
        "question": "Which mode opens a file for appending data?",
        "options": ["\"r\"", "\"w\"", "\"a\"", "\"x\""],
        "answer": "\"a\"",
        "explanation": "Mode \"a\" opens a file for appending at the end without erasing existing contents."
    },
    {
        "question": "What is the purpose of the with statement when handling files?",
        "options": ["It speeds up file reading", "It automatically closes the file after use", "It converts the file to a string", "It deletes the file"],
        "answer": "It automatically closes the file after use",
        "explanation": "Using 'with open(...)' ensures the file is properly closed when the block finishes, even if an error occurs."
    },
    {
        "question": "Which keyword is used to create a class in Python?",
        "options": ["class", "Class", "object", "def"],
        "answer": "class",
        "explanation": "Python classes are defined using the lowercase 'class' keyword."
    },
    {
        "question": "What is the term for a variable that belongs to an object?",
        "options": ["local variable", "instance attribute", "global variable", "static variable"],
        "answer": "instance attribute",
        "explanation": "Variables attached to a specific object (typically via self.name) are called instance attributes."
    },
    {
        "question": "How does a class inherit from another class in Python?",
        "options": ["Using the inherits keyword", "Using the extends keyword", "By placing the parent class name in parentheses after the class name", "Using the implements keyword"],
        "answer": "By placing the parent class name in parentheses after the class name",
        "explanation": "In Python, inheritance is written as class Child(Parent):."
    },
    {
        "question": "What is encapsulation in object-oriented programming?",
        "options": ["Hiding internal details of an object", "Creating multiple classes", "Deleting objects", "Converting data types"],
        "answer": "Hiding internal details of an object",
        "explanation": "Encapsulation bundles data and methods inside a class and restricts direct access to internal implementation details."
    },
    {
        "question": "What is polymorphism in object-oriented programming?",
        "options": ["Having multiple constructors", "The ability of different objects to respond to the same method differently", "Hiding data", "Creating private variables"],
        "answer": "The ability of different objects to respond to the same method differently",
        "explanation": "Polymorphism allows objects of different classes to share the same interface or method name while behaving differently."
    },
    {
        "question": "What is the name of the special method used as a constructor in Python classes?",
        "options": ["__start__", "__init__", "__new__", "__construct__"],
        "answer": "__init__",
        "explanation": "The __init__ method is automatically called to initialize a newly created object's attributes."
    },
    {
        "question": "What does the self parameter represent in a class method?",
        "options": ["A global variable", "The current instance of the class", "The parent class", "A static variable"],
        "answer": "The current instance of the class",
        "explanation": "self refers to the specific object instance on which the method was called, giving access to its attributes."
    },
    {
        "question": "What is an iterator in Python?",
        "options": ["An object that can be looped over one element at a time", "A function that returns a list", "A type of variable", "A loop statement"],
        "answer": "An object that can be looped over one element at a time",
        "explanation": "An iterator implements __iter__() and __next__() so elements can be fetched sequentially."
    },
    {
        "question": "Which keyword is used to create a generator function?",
        "options": ["return", "yield", "generate", "next"],
        "answer": "yield",
        "explanation": "Using yield in a function turns it into a generator that produces values lazily one at a time."
    },
    {
        "question": "What type of function is defined using the lambda keyword?",
        "options": ["A named function", "An anonymous function", "A recursive function", "A static function"],
        "answer": "An anonymous function",
        "explanation": "A lambda expression creates a small, single-expression anonymous function without using def."
    },
    {
        "question": "What does the map() function do?",
        "options": ["Filters elements from an iterable", "Applies a function to all items in an iterable", "Sorts an iterable", "Combines two iterables"],
        "answer": "Applies a function to all items in an iterable",
        "explanation": "map(func, iterable) applies func to every element of iterable and returns an iterator of results."
    },
    {
        "question": "What does the filter() function do?",
        "options": ["Applies a function to every element", "Returns elements that satisfy a condition", "Reverses a list", "Joins two lists"],
        "answer": "Returns elements that satisfy a condition",
        "explanation": "filter(func, iterable) keeps only the elements for which func returns True."
    },
    {
        "question": "What does the zip() function do?",
        "options": ["Compresses files", "Combines multiple iterables element-wise", "Removes duplicates", "Sorts elements"],
        "answer": "Combines multiple iterables element-wise",
        "explanation": "zip() pairs corresponding elements from two or more iterables into tuples."
    },
    {
        "question": "What does the enumerate() function return?",
        "options": ["A dictionary of values", "Index-value pairs from an iterable", "A sorted list", "A single value"],
        "answer": "Index-value pairs from an iterable",
        "explanation": "enumerate() yields (index, item) pairs as you loop over an iterable."
    },
    {
        "question": "What does *args allow a function to accept?",
        "options": ["A fixed number of keyword arguments", "A variable number of positional arguments", "Only one argument", "No arguments"],
        "answer": "A variable number of positional arguments",
        "explanation": "*args collects any extra positional arguments passed to a function into a tuple."
    },
    {
        "question": "What does **kwargs allow a function to accept?",
        "options": ["A variable number of keyword arguments", "A variable number of positional arguments", "Only string arguments", "No arguments"],
        "answer": "A variable number of keyword arguments",
        "explanation": "**kwargs collects any extra keyword arguments passed to a function into a dictionary."
    },
    {
        "question": "Which of the following is an example of list comprehension?",
        "options": ["[x for x in range(5)]", "for x in range(5): print(x)", "list(range(5)).sort()", "x = [1, 2, 3]"],
        "answer": "[x for x in range(5)]",
        "explanation": "List comprehensions use a concise bracket syntax like [expression for item in iterable] to build a new list."
    },
    {
        "question": "What is the purpose of a virtual environment in Python?",
        "options": ["To speed up code execution", "To isolate project dependencies", "To compile Python code", "To create graphical interfaces"],
        "answer": "To isolate project dependencies",
        "explanation": "A virtual environment keeps packages for each project separate so versions do not conflict."
    },
    {
        "question": "Which command is used to install a package using pip?",
        "options": ["pip get", "pip install", "pip add", "pip new"],
        "answer": "pip install",
        "explanation": "'pip install <package>' downloads and installs Python libraries from PyPI."
    },
    {
        "question": "Which module is used to work with JSON data in Python?",
        "options": ["json", "jsonlib", "pyjson", "jsonify"],
        "answer": "json",
        "explanation": "Python's built-in json module provides functions to serialize and parse JSON data."
    },
    {
        "question": "Which function converts a Python object into a JSON string?",
        "options": ["json.load()", "json.dumps()", "json.read()", "json.parse()"],
        "answer": "json.dumps()",
        "explanation": "json.dumps() ('dump string') converts a Python dictionary or list into a JSON-formatted string."
    },
    {
        "question": "What is a decorator in Python?",
        "options": ["A function that modifies another function's behavior", "A type of loop", "A built-in data type", "A comment style"],
        "answer": "A function that modifies another function's behavior",
        "explanation": "A decorator wraps another function to extend or alter its behavior without changing its source code."
    },
    {
        "question": "Which symbol is used to apply a decorator to a function?",
        "options": ["#", "@", "&", "$"],
        "answer": "@",
        "explanation": "Placing @decorator_name directly above a function definition applies that decorator to the function."
    },
    {
        "question": "Which of the following is considered good practice for naming variables in Python?",
        "options": ["Using camelCase for everything", "Using descriptive lowercase names with underscores", "Using single letters always", "Using uppercase for all variables"],
        "answer": "Using descriptive lowercase names with underscores",
        "explanation": "PEP 8 recommends snake_case (descriptive lowercase words separated by underscores) for Python variable names."
    },
    {
        "question": "What is the scope of a variable defined inside a function called?",
        "options": ["Global scope", "Local scope", "Module scope", "Class scope"],
        "answer": "Local scope",
        "explanation": "Variables created inside a function belong to its local scope and are only accessible inside that function."
    },
    {
        "question": "Which keyword allows a function to modify a global variable inside its body?",
        "options": ["global", "nonlocal", "public", "extern"],
        "answer": "global",
        "explanation": "Declaring 'global var_name' inside a function lets assignments update the module-level variable."
    },
    {
        "question": "What is the correct way to import only the sqrt function from the math module?",
        "options": ["import math.sqrt", "from math import sqrt", "include math.sqrt", "using math import sqrt"],
        "answer": "from math import sqrt",
        "explanation": "'from math import sqrt' imports just sqrt directly into the current namespace."
    }
]

gk_questions = [
    {
        "question": "What is the capital of France?",
        "options": ["Berlin", "Madrid", "Paris", "Rome"],
        "answer": "Paris",
        "explanation": "Paris is the capital and largest city of France."
    },
    {
        "question": "Which is the largest continent by area?",
        "options": ["Africa", "Asia", "Europe", "North America"],
        "answer": "Asia",
        "explanation": "Asia covers roughly 30% of Earth's total land area, making it the largest continent."
    },
    {
        "question": "Which river is known as the longest river in the world?",
        "options": ["Amazon River", "Nile River", "Yangtze River", "Mississippi River"],
        "answer": "Nile River",
        "explanation": "The Nile River in northeastern Africa stretches about 6,650 km and is widely recognized as the longest river."
    },
    {
        "question": "What is the capital of India?",
        "options": ["Mumbai", "Kolkata", "New Delhi", "Chennai"],
        "answer": "New Delhi",
        "explanation": "New Delhi is the capital city of India and the seat of the Indian government."
    },
    {
        "question": "Which is the smallest country in the world by area?",
        "options": ["Monaco", "Vatican City", "San Marino", "Liechtenstein"],
        "answer": "Vatican City",
        "explanation": "Vatican City covers only about 0.49 square kilometers, making it the smallest independent state in the world."
    },
    {
        "question": "Which country is known as the Land of the Rising Sun?",
        "options": ["China", "Japan", "Thailand", "South Korea"],
        "answer": "Japan",
        "explanation": "Japan's name (Nihon/Nippon) literally translates to 'origin of the sun', hence 'Land of the Rising Sun'."
    },
    {
        "question": "Which desert is the largest hot desert in the world?",
        "options": ["Gobi Desert", "Kalahari Desert", "Sahara Desert", "Thar Desert"],
        "answer": "Sahara Desert",
        "explanation": "The Sahara Desert in North Africa spans over 9 million square kilometers, making it the largest hot desert."
    },
    {
        "question": "Mount Everest is located in which mountain range?",
        "options": ["Andes", "Alps", "Himalayas", "Rockies"],
        "answer": "Himalayas",
        "explanation": "Mount Everest sits on the border of Nepal and China in the Himalayan mountain range."
    },
    {
        "question": "Which is the largest ocean on Earth?",
        "options": ["Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean"],
        "answer": "Pacific Ocean"
    },
    {
        "question": "Which Indian state is known as the Land of Five Rivers?",
        "options": ["Punjab", "Haryana", "Rajasthan", "Gujarat"],
        "answer": "Punjab"
    },
    {
        "question": "Who was the first President of India?",
        "options": ["Jawaharlal Nehru", "Dr. Rajendra Prasad", "Mahatma Gandhi", "Sardar Patel"],
        "answer": "Dr. Rajendra Prasad"
    },
    {
        "question": "In which year did India gain independence?",
        "options": ["1945", "1946", "1947", "1950"],
        "answer": "1947"
    },
    {
        "question": "Who is known as the Father of the Nation in India?",
        "options": ["Jawaharlal Nehru", "Bhagat Singh", "Mahatma Gandhi", "Subhas Chandra Bose"],
        "answer": "Mahatma Gandhi"
    },
    {
        "question": "Which ancient civilization built the Great Pyramids of Giza?",
        "options": ["Mesopotamians", "Egyptians", "Romans", "Greeks"],
        "answer": "Egyptians"
    },
    {
        "question": "Who was the first Prime Minister of independent India?",
        "options": ["Lal Bahadur Shastri", "Jawaharlal Nehru", "Indira Gandhi", "Morarji Desai"],
        "answer": "Jawaharlal Nehru"
    },
    {
        "question": "Which gas do plants absorb from the atmosphere for photosynthesis?",
        "options": ["Oxygen", "Nitrogen", "Carbon dioxide", "Hydrogen"],
        "answer": "Carbon dioxide"
    },
    {
        "question": "What is the powerhouse of the cell called?",
        "options": ["Nucleus", "Ribosome", "Mitochondria", "Golgi body"],
        "answer": "Mitochondria"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Venus", "Mars", "Jupiter", "Saturn"],
        "answer": "Mars"
    },
    {
        "question": "What is the chemical symbol for gold?",
        "options": ["Ag", "Au", "Gd", "Go"],
        "answer": "Au"
    },
    {
        "question": "Which force keeps planets in orbit around the sun?",
        "options": ["Magnetic force", "Gravitational force", "Nuclear force", "Frictional force"],
        "answer": "Gravitational force"
    },
    {
        "question": "Who developed the theory of relativity?",
        "options": ["Isaac Newton", "Albert Einstein", "Niels Bohr", "Galileo Galilei"],
        "answer": "Albert Einstein"
    },
    {
        "question": "What is the chemical formula for water?",
        "options": ["H2O", "CO2", "O2", "HO2"],
        "answer": "H2O"
    },
    {
        "question": "Which organ in the human body is primarily responsible for pumping blood?",
        "options": ["Liver", "Heart", "Lungs", "Kidney"],
        "answer": "Heart"
    },
    {
        "question": "What is the study of stars and celestial objects called?",
        "options": ["Geology", "Astronomy", "Biology", "Meteorology"],
        "answer": "Astronomy"
    },
    {
        "question": "Which Indian space agency is responsible for the country's space missions?",
        "options": ["NASA", "ESA", "ISRO", "JAXA"],
        "answer": "ISRO"
    },
    {
        "question": "What was the name of India's first satellite, launched in 1975?",
        "options": ["Aryabhata", "Chandrayaan", "Mangalyaan", "Rohini"],
        "answer": "Aryabhata"
    },
    {
        "question": "Which mission was India's first successful mission to Mars?",
        "options": ["Chandrayaan-1", "Mangalyaan", "Gaganyaan", "Aditya-L1"],
        "answer": "Mangalyaan"
    },
    {
        "question": "Which agency operates the International Space Station along with other partners?",
        "options": ["ISRO", "NASA", "ESA", "SpaceX"],
        "answer": "NASA"
    },
    {
        "question": "In which year did Neil Armstrong become the first person to walk on the Moon?",
        "options": ["1965", "1969", "1972", "1959"],
        "answer": "1969"
    },
    {
        "question": "The Olympic Games are held every how many years?",
        "options": ["2 years", "3 years", "4 years", "5 years"],
        "answer": "4 years"
    },
    {
        "question": "In which country were the first modern Olympic Games held?",
        "options": ["France", "Greece", "England", "Italy"],
        "answer": "Greece"
    },
    {
        "question": "How many players are there in a cricket team on the field at one time?",
        "options": ["9", "10", "11", "12"],
        "answer": "11"
    },
    {
        "question": "How many players are there in a standard football team on the field?",
        "options": ["9", "10", "11", "12"],
        "answer": "11"
    },
    {
        "question": "Which trophy is awarded to the winner of the Cricket World Cup?",
        "options": ["The Ashes", "ICC Cricket World Cup Trophy", "Champions Trophy", "World Test Championship Mace"],
        "answer": "ICC Cricket World Cup Trophy"
    },
    {
        "question": "Which country has won the most FIFA World Cup titles?",
        "options": ["Germany", "Argentina", "Brazil", "Italy"],
        "answer": "Brazil"
    },
    {
        "question": "Who wrote the famous play Romeo and Juliet?",
        "options": ["Charles Dickens", "William Shakespeare", "Leo Tolstoy", "Mark Twain"],
        "answer": "William Shakespeare"
    },
    {
        "question": "Who wrote the Indian epic Ramayana?",
        "options": ["Ved Vyasa", "Valmiki", "Kalidasa", "Tulsidas"],
        "answer": "Valmiki"
    },
    {
        "question": "The Nobel Prize is awarded in memory of which scientist?",
        "options": ["Alfred Nobel", "Marie Curie", "Isaac Newton", "Albert Einstein"],
        "answer": "Alfred Nobel"
    },
    {
        "question": "In which city is the Nobel Prize ceremony, except the Peace Prize, held?",
        "options": ["Oslo", "Stockholm", "Geneva", "Copenhagen"],
        "answer": "Stockholm"
    },
    {
        "question": "Who was the first Indian to win a Nobel Prize?",
        "options": ["C.V. Raman", "Rabindranath Tagore", "Mother Teresa", "Amartya Sen"],
        "answer": "Rabindranath Tagore"
    },
    {
        "question": "How many fundamental rights are guaranteed by the Indian Constitution?",
        "options": ["5", "6", "7", "8"],
        "answer": "6"
    },
    {
        "question": "Who is regarded as the chief architect of the Indian Constitution?",
        "options": ["Mahatma Gandhi", "Dr. B.R. Ambedkar", "Jawaharlal Nehru", "Sardar Patel"],
        "answer": "Dr. B.R. Ambedkar"
    },
    {
        "question": "On which date did the Indian Constitution come into effect?",
        "options": ["15 August 1947", "26 January 1950", "2 October 1948", "26 November 1949"],
        "answer": "26 January 1950"
    },
    {
        "question": "Who invented the telephone?",
        "options": ["Thomas Edison", "Alexander Graham Bell", "Nikola Tesla", "Michael Faraday"],
        "answer": "Alexander Graham Bell"
    },
    {
        "question": "Who is credited with inventing the light bulb?",
        "options": ["Nikola Tesla", "Thomas Edison", "James Watt", "Guglielmo Marconi"],
        "answer": "Thomas Edison"
    },
    {
        "question": "Who invented the World Wide Web?",
        "options": ["Bill Gates", "Steve Jobs", "Tim Berners-Lee", "Mark Zuckerberg"],
        "answer": "Tim Berners-Lee"
    },
    {
        "question": "Which scientist proposed the laws of motion and universal gravitation?",
        "options": ["Albert Einstein", "Isaac Newton", "Galileo Galilei", "Johannes Kepler"],
        "answer": "Isaac Newton"
    },
    {
        "question": "What is the largest mammal in the world?",
        "options": ["African Elephant", "Blue Whale", "Giraffe", "Polar Bear"],
        "answer": "Blue Whale"
    },
    {
        "question": "Which is the tallest mountain peak in the world?",
        "options": ["K2", "Kangchenjunga", "Mount Everest", "Lhotse"],
        "answer": "Mount Everest"
    },
    {
        "question": "Which country is known as the Land of the Golden Pagodas?",
        "options": ["Thailand", "Myanmar", "Cambodia", "Vietnam"],
        "answer": "Myanmar"
    }
]

cs_questions = [
    {
        "question": "What does CPU stand for?",
        "options": ["Central Processing Unit", "Central Program Unit", "Computer Personal Unit", "Central Processor Utility"],
        "answer": "Central Processing Unit",
        "explanation": "CPU stands for Central Processing Unit, the primary component that executes instructions in a computer."
    },
    {
        "question": "What does RAM stand for?",
        "options": ["Random Access Memory", "Read Access Memory", "Random Active Memory", "Read Active Memory"],
        "answer": "Random Access Memory",
        "explanation": "RAM stands for Random Access Memory, which allows data to be read and written in roughly the same time regardless of location."
    },
    {
        "question": "Which type of memory is volatile?",
        "options": ["ROM", "RAM", "Hard Disk", "SSD"],
        "answer": "RAM",
        "explanation": "RAM is volatile memory because it loses all stored data when power is turned off, unlike ROM, HDDs, or SSDs."
    },
    {
        "question": "What does ROM stand for?",
        "options": ["Read Only Memory", "Random Only Memory", "Read Operational Memory", "Random Operational Memory"],
        "answer": "Read Only Memory",
        "explanation": "ROM stands for Read Only Memory, which permanently stores essential startup firmware such as BIOS/UEFI."
    },
    {
        "question": "Which storage device uses flash memory and has no moving parts?",
        "options": ["HDD", "SSD", "Floppy Disk", "CD-ROM"],
        "answer": "SSD",
        "explanation": "A Solid State Drive (SSD) stores data on flash memory chips with no spinning disks or mechanical heads."
    },
    {
        "question": "What does HDD stand for?",
        "options": ["Hard Disk Drive", "High Density Drive", "Hard Data Drive", "High Disk Drive"],
        "answer": "Hard Disk Drive",
        "explanation": "HDD stands for Hard Disk Drive, a traditional magnetic storage device that uses spinning platters."
    },
    {
        "question": "Which of the following is an example of an operating system?",
        "options": ["Microsoft Word", "Linux", "Photoshop", "Chrome"],
        "answer": "Linux",
        "explanation": "Linux is an operating system that manages hardware and software, whereas Word, Photoshop, and Chrome are applications."
    },
    {
        "question": "Which operating system is open source and free to use?",
        "options": ["Windows", "macOS", "Linux", "iOS"],
        "answer": "Linux",
        "explanation": "Linux is distributed under open-source licenses like the GPL, allowing anyone to inspect, modify, and use it freely."
    },
    {
        "question": "What is the core component of the Linux operating system called?",
        "options": ["Shell", "Kernel", "Terminal", "Daemon"],
        "answer": "Kernel"
    },
    {
        "question": "Which company developed the Windows operating system?",
        "options": ["Apple", "Microsoft", "Google", "IBM"],
        "answer": "Microsoft"
    },
    {
        "question": "What does the term networking refer to in computers?",
        "options": ["Connecting computers to share resources", "Writing computer programs", "Designing hardware", "Installing software"],
        "answer": "Connecting computers to share resources"
    },
    {
        "question": "What does HTTP stand for?",
        "options": ["HyperText Transfer Protocol", "High Transfer Text Protocol", "HyperText Transmission Process", "Home Tool Transfer Protocol"],
        "answer": "HyperText Transfer Protocol"
    },
    {
        "question": "What does HTTPS add to HTTP?",
        "options": ["Faster speed", "Encryption and security", "Larger bandwidth", "Better graphics"],
        "answer": "Encryption and security"
    },
    {
        "question": "What does DNS stand for?",
        "options": ["Domain Name System", "Digital Network Server", "Data Naming Service", "Domain Network Security"],
        "answer": "Domain Name System"
    },
    {
        "question": "What is the main function of DNS?",
        "options": ["It stores web page content", "It translates domain names into IP addresses", "It encrypts data", "It manages email servers"],
        "answer": "It translates domain names into IP addresses"
    },
    {
        "question": "What is an IP address used for?",
        "options": ["Identifying a device on a network", "Storing files", "Running programs", "Displaying graphics"],
        "answer": "Identifying a device on a network"
    },
    {
        "question": "How many bits are there in an IPv4 address?",
        "options": ["16", "32", "64", "128"],
        "answer": "32"
    },
    {
        "question": "What is the binary number system based on?",
        "options": ["Base 8", "Base 2", "Base 10", "Base 16"],
        "answer": "Base 2"
    },
    {
        "question": "What is the decimal equivalent of the binary number 1010?",
        "options": ["8", "9", "10", "12"],
        "answer": "10"
    },
    {
        "question": "Which number system uses digits from 0 to 9 and letters A to F?",
        "options": ["Binary", "Octal", "Decimal", "Hexadecimal"],
        "answer": "Hexadecimal"
    },
    {
        "question": "What is an algorithm?",
        "options": ["A programming language", "A step-by-step procedure to solve a problem", "A type of hardware", "A database query"],
        "answer": "A step-by-step procedure to solve a problem"
    },
    {
        "question": "Which data structure uses First In First Out order?",
        "options": ["Stack", "Queue", "Tree", "Graph"],
        "answer": "Queue"
    },
    {
        "question": "Which data structure uses Last In First Out order?",
        "options": ["Queue", "Stack", "Linked List", "Array"],
        "answer": "Stack"
    },
    {
        "question": "What is a linked list composed of?",
        "options": ["Rows and columns", "Nodes connected via pointers", "Keys and values", "Fixed-size blocks only"],
        "answer": "Nodes connected via pointers"
    },
    {
        "question": "Which data structure represents hierarchical relationships using nodes and edges?",
        "options": ["Array", "Tree", "Queue", "Stack"],
        "answer": "Tree"
    },
    {
        "question": "What does SQL stand for?",
        "options": ["Structured Query Language", "Simple Query Language", "Sequential Query Language", "Structured Question Language"],
        "answer": "Structured Query Language"
    },
    {
        "question": "Which SQL command is used to retrieve data from a database?",
        "options": ["GET", "SELECT", "FETCH", "SHOW"],
        "answer": "SELECT"
    },
    {
        "question": "Which SQL command is used to add new records to a table?",
        "options": ["ADD", "INSERT", "CREATE", "UPDATE"],
        "answer": "INSERT"
    },
    {
        "question": "Which SQL command is used to remove a table completely from a database?",
        "options": ["DELETE", "REMOVE", "DROP", "CLEAR"],
        "answer": "DROP"
    },
    {
        "question": "What is a primary key in a database table?",
        "options": ["A key that unlocks the database", "A unique identifier for each record", "A password field", "A foreign reference"],
        "answer": "A unique identifier for each record"
    },
    {
        "question": "What is the main function of a compiler?",
        "options": ["It executes code line by line", "It translates the entire source code into machine code before execution", "It only checks syntax errors", "It runs only in a browser"],
        "answer": "It translates the entire source code into machine code before execution"
    },
    {
        "question": "What is the main function of an interpreter?",
        "options": ["It converts source code into machine code line by line during execution", "It compiles code once and stores it", "It only formats code", "It manages hardware devices"],
        "answer": "It converts source code into machine code line by line during execution"
    },
    {
        "question": "Which of the following is an example of system software?",
        "options": ["Operating System", "Web Browser", "Word Processor", "Video Game"],
        "answer": "Operating System"
    },
    {
        "question": "Which of the following is an example of application software?",
        "options": ["Kernel", "Device Driver", "Microsoft Excel", "BIOS"],
        "answer": "Microsoft Excel"
    },
    {
        "question": "What is cyber security primarily concerned with?",
        "options": ["Increasing internet speed", "Protecting systems and data from digital attacks", "Designing websites", "Managing hardware inventory"],
        "answer": "Protecting systems and data from digital attacks"
    },
    {
        "question": "What is a firewall used for in cyber security?",
        "options": ["Increasing internet speed", "Monitoring and controlling network traffic for security", "Storing passwords", "Compiling code"],
        "answer": "Monitoring and controlling network traffic for security"
    },
    {
        "question": "What is phishing?",
        "options": ["A type of computer hardware", "A fraudulent attempt to obtain sensitive information", "A programming technique", "A database operation"],
        "answer": "A fraudulent attempt to obtain sensitive information"
    },
    {
        "question": "What is cloud computing?",
        "options": ["Storing and processing data using local hardware only", "Delivering computing services over the internet", "A type of programming language", "A hardware component"],
        "answer": "Delivering computing services over the internet"
    },
    {
        "question": "Which of the following is a popular cloud computing platform?",
        "options": ["Amazon Web Services", "Microsoft Word", "Adobe Photoshop", "VLC Media Player"],
        "answer": "Amazon Web Services"
    },
    {
        "question": "What is Git primarily used for?",
        "options": ["Version control of source code", "Designing user interfaces", "Compiling programs", "Managing databases"],
        "answer": "Version control of source code"
    },
    {
        "question": "What is GitHub?",
        "options": ["A programming language", "A web-based hosting platform for Git repositories", "An operating system", "A type of database"],
        "answer": "A web-based hosting platform for Git repositories"
    },
    {
        "question": "Which Git command is used to create a copy of a repository on your local machine?",
        "options": ["git copy", "git clone", "git fork", "git pull"],
        "answer": "git clone"
    },
    {
        "question": "Which Git command is used to save changes to the local repository?",
        "options": ["git save", "git commit", "git push", "git update"],
        "answer": "git commit"
    },
    {
        "question": "Which Git command uploads local commits to a remote repository?",
        "options": ["git upload", "git push", "git send", "git commit"],
        "answer": "git push"
    },
    {
        "question": "What is the primary function of the control unit in a CPU?",
        "options": ["Storing data permanently", "Directing the operation of the processor", "Displaying graphics", "Connecting to the internet"],
        "answer": "Directing the operation of the processor"
    },
    {
        "question": "Which component temporarily stores data that the CPU is actively using?",
        "options": ["Cache memory", "Hard disk", "Optical drive", "Power supply"],
        "answer": "Cache memory"
    },
    {
        "question": "What is the main purpose of an operating system?",
        "options": ["To manage hardware and software resources of a computer", "To create documents", "To browse the internet", "To design graphics"],
        "answer": "To manage hardware and software resources of a computer"
    },
    {
        "question": "What does BIOS stand for?",
        "options": ["Basic Input Output System", "Binary Input Output System", "Basic Internal Operating System", "Basic Integrated Operating System"],
        "answer": "Basic Input Output System"
    },
    {
        "question": "Which protocol is used to send emails?",
        "options": ["FTP", "SMTP", "HTTP", "SSH"],
        "answer": "SMTP"
    },
    {
        "question": "Which term describes a network confined to a small geographic area, such as an office building?",
        "options": ["WAN", "LAN", "MAN", "PAN"],
        "answer": "LAN"
    }
]