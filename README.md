# Python Unit Converter

A command-line unit converter built using Python. It converts length, weight and temperature through an interactive menu and handles invalid inputs without crashing.

**Developed for:** Workora Python Development Internship – Task 1

## Features

- 14 conversions across length, weight and temperature.
- Separate Python functions for each conversion.
- Input validation and error handling.
- Supports negative numbers and comma-separated amounts.
- Rejects temperatures below absolute zero.
- Displays results up to two decimal places.
- Handles invalid menu choices and empty inputs.
- Supports clean program exit.

## Technologies Used

- Python 3
- Python Standard Library
- Git and GitHub

## Project Screenshot

![Python Unit Converter Screenshot](screenshot.png)

## How to Run

1. Install Python 3.10 or newer.
2. Open the project folder in the terminal.
3. Run the converter:

```bash
python converter.py
```

4. Run automated checks:

```bash
python check.py
```

5. Run the sample session:

```bash
python converter.py --replay data/sample-session.txt
```

## How I Tested It

- Successfully passed all 16 automated checks.
- Tested length, weight and temperature conversions.
- Tested invalid menu choices, empty inputs and invalid amounts.
- Tested Indian-style comma-separated numbers such as 1,00,000.
- Tested temperatures below absolute zero.
- Tested clean exit using Ctrl+C.
- Tested the supplied wrong-input and sample-session replay files.

## Sample Run

```text
Unit converter: choose a number, then type the amount.
  Length                       Weight                       Temperature
  1  km to miles               7  kg to pounds             11  Celsius to Fahrenheit
  2  miles to km                8  pounds to kg             12  Fahrenheit to Celsius
  3  m to feet                  9  g to ounces              13  Celsius to Kelvin
  4  feet to m                 10  ounces to g              14  Kelvin to Celsius
  5  cm to inches
  6  inches to cm
  0  quit
Choose a conversion (0 to quit): 1
Enter amount in km: 21.1
21.10 km = 13.11 miles
Choose a conversion (0 to quit): 11
Enter amount in Celsius: 37
37.00 Celsius = 98.60 Fahrenheit
Choose a conversion (0 to quit): 7
Enter amount in kg: 65
65.00 kg = 143.30 pounds
Choose a conversion (0 to quit): seven
Please use digits only: choose a number from 0 to 14, or q to quit.
Choose a conversion (0 to quit): 15
There is no option 15: choose a number from 0 to 14.
Choose a conversion (0 to quit): 3
Enter amount in m: 1,500
1500.00 m = 4921.26 feet
Choose a conversion (0 to quit): 5
Enter amount in cm: 12cm
Please enter a valid number, such as 12, 12.5, -40 or 1,500.
Choose a conversion (0 to quit): 14
Enter amount in Kelvin: -5
-5.0 Kelvin is below absolute zero.
Choose a conversion (0 to quit): 0
Done: 4 conversions. Goodbye.
```

## What I Learned

Through this project, I improved my Python programming skills and learned how to use functions, modules, input validation and exception handling. I also gained practical experience with automated testing, Git and GitHub. Handling invalid user inputs without crashing the program was an important learning experience.

---

**Thank you!**