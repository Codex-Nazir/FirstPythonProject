# 🎮 Number Guessing Game (Python)

A simple command-line Number Guessing Game built using Python. The game randomly selects a number within a user-defined range, and the player has **7 chances** to guess the correct number.

---

## 📌 Features

- 🎲 Random number generation
- 📥 User-defined lower and upper bounds
- 🔢 Maximum of 7 guessing attempts
- 📈 Feedback after every guess
  - Too High
  - Too Low
  - Correct Guess
- 🏆 Displays the number of attempts taken if the player wins
- ❌ Reveals the correct number if all attempts are used

---

## 🛠 Technologies Used

- Python 3
- Random Module (`random`)

---

## 📂 Project Structure

```text
Number-Guessing-Game/
│
├── number_guessing_game.py
├── README.md
└── requirements.txt
```

---

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/Codex-Nazir/Number-Guessing-Game.git
```

### 2. Navigate to the project folder

```bash
cd Number-Guessing-Game
```

### 3. Run the program

```bash
python number_guessing_game.py
```

---

## 🎮 Gameplay

```
Hi!, welcome to the Number Guessing Game.
You have 7 chances to guess the number.

Enter the Lower Bound: 1
Enter the Upper Bound: 100

You have to guess a number between 1 and 100.

Enter your guess: 50
Too High! Try a lower number.

Enter your guess: 25
Too Low! Try a higher number.

Enter your guess: 37
Correct! The number is 37.
You guessed it in 3 attempts.
```

---

## 📚 Concepts Used

- Variables
- User Input
- Conditional Statements (`if`, `elif`, `else`)
- Loops (`while`)
- Random Number Generation
- Counters
- Basic Game Logic

---

## 💡 Future Improvements

- Add difficulty levels (Easy, Medium, Hard)
- Add score system
- Display remaining attempts
- Validate invalid inputs
- Allow players to play multiple rounds
- Create a graphical interface using Tkinter or Pygame
- Add a timer for each guess

---

## 👨‍💻 Author

**Nazir**

- GitHub: https://github.com/Codex-Nazir

---

⭐ If you like this project, consider giving it a star!