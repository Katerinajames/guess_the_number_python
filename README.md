

# guess_the_number.py

A Python game where the computer picks a random number between 1 and 1000 and the user guesses until they find it.

### How It Works

The program picks a secret number with `random.randint(1, 1000)`. The user enters guesses in a `while` loop that runs until the guess equals the secret number. After each guess, the program prints `Too low` or `Too high` to help the user, and `Excellent! You guessed the number!` when the guess is correct.

### Features

- Random number with `random.randint(1, 1000)`
- Loop with `while guess != number`
- User input converted with `int(input(...))`
- Hints with `if / elif / else`

### How to Run

```bash
python guess_the_number.py
```

### Example

```

I have a number between 1 and 1000
Can you guess my number?
Please type your guess: 100
Too high
Please type your guess: 30
Too low
Please type your guess: 42
Excellent! You guessed the number!
```
