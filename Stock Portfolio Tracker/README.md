# Stock Portfolio Tracker

A simple command-line Python application to track your stock portfolio, calculate total investment, and save your portfolio to a CSV file.

## Features
- Add stocks and their quantities interactively.
- Calculates the total investment value based on hardcoded stock prices.
- Saves your portfolio details to a CSV file (`portfolio.csv`).
- Supports the following stocks: Apple (AAPL), Tesla (TSLA), Microsoft (MSFT), Google (GOOGL).

## How It Works
1. The program displays available stock symbols.
2. You enter the stock symbol and quantity you own.
3. Type `done` when you are finished adding stocks.
4. The program calculates your total investment and saves the details to `portfolio.csv`.

## Example
```
Welcome to Stock Portfolio Tracker!
Available Stock: AAPL, TSLA, MSFT, GOOGL
Type 'done' when finished.

Enter stock symbol: AAPL
Enter quantity for AAPL: 12
Enter stock symbol: done
Your total invesment value is $2160

Portfolio saved to 'portfolio.csv' successfully!
```

## Output CSV Example
| Stock | Quantity | Price | Total value |
|-------|----------|-------|-------------|
| AAPL  |   12     |  180  |   2160      |
|       |          |Grand Total| 2160     |

## Requirements
- Python 3.11 or higher

## How to Run
1. Open a terminal in the project directory.
2. Run the following command:
   ```
   python main.py
   ```
3. Follow the on-screen instructions.

## Project Structure
- `main.py` - Main application script.
- `portfolio.csv` - Output file with your portfolio summary.
- `pyproject.toml` - Project metadata.
- `README.md` - Project documentation.

## License
This project is for educational purposes.
