# 🧮 Basic Calculator in Python

## 📌 Project Description

This is a simple command-line calculator built using Python. It allows users to perform basic arithmetic operations such as addition, subtraction, multiplication, and division on multiple numbers entered by the user.

The project demonstrates the use of:

* Functions
* Loops
* User input
* Variable-length arguments (`*args`)
* Conditional statements

---

## ✨ Features

* ➕ Addition of multiple numbers
* ➖ Subtraction of multiple numbers
* ✖️ Multiplication of multiple numbers
* ➗ Division operation
* Menu-driven interface
* Exit option
* Basic error handling for division by zero

---

## 🛠️ Technologies Used

* Python 3.x

---

## 📂 Project Structure

```
Basic-Calculator/
│── calculator.py
└── README.md
```

---

## ▶️ How to Run

1. Clone this repository.

```bash
git clone https://github.com/your-username/basic-calculator.git
```

2. Navigate to the project folder.

```bash
cd basic-calculator
```

3. Run the Python file.

```bash
python calculator.py
```

---

## 📖 Usage

```
Basic calculator

Operations
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Exit

Choose an option (1-5): 1
Enter numbers separated by spaces:
10 20 30

Result: 60.0
```

---

## ⚠️ Note

The current version has a few limitations:

* The subtraction function starts from `0`, so it subtracts all numbers from zero instead of subtracting subsequent numbers from the first number.
* The division function initializes the result as `0`, so division will always return `0`. It should instead start with the first entered number and divide by the remaining numbers.

These can be improved in future updates.

---

## 🚀 Future Improvements

* Support decimal precision
* Improve subtraction and division logic
* Add modulo and exponent operations
* Create a graphical user interface (GUI)
* Add unit tests
* Improve input validation

---

## 👩‍💻 Author

**Rakshita**

---

## 📄 License

This project is open source and available under the MIT License.
