def display_menu():
    print("\n" + "="*50)
    print("STOCK PORTFOLIO TRACKER")
    print("="*50)
    print("1. Add stocks to portfolio")
    print("2. View portfolio and total investment")
    print("3. Save portfolio to file")
    print("4. Exit")
    print("="*50)

def display_available_stocks(stock_prices):
    print("\nAvailable Stocks:")
    print("-" * 30)
    for stock, price in stock_prices.items():
        print(f"{stock}: ${price}")
    print("-" * 30)

def add_stocks_to_portfolio(stock_prices, portfolio):
    display_available_stocks(stock_prices)
    
    while True:
        stock_name = input("\nEnter stock symbol (or 'done' to finish): ").upper()
        
        if stock_name == 'DONE':
            break
        
        if stock_name not in stock_prices:
            print(f"Error: '{stock_name}' not found in available stocks.")
            continue
        
        try:
            quantity = int(input(f"Enter quantity for {stock_name}: "))
            if quantity <= 0:
                print("Quantity must be positive.")
                continue
            
            if stock_name in portfolio:
                portfolio[stock_name] += quantity
            else:
                portfolio[stock_name] = quantity
            
            print(f"✓ Added {quantity} shares of {stock_name}")
            
        except ValueError:
            print("Please enter a valid number for quantity.")

def calculate_total_investment(stock_prices, portfolio):
    if not portfolio:
        print("\nYour portfolio is empty!")
        return 0
    
    total_value = 0
    print("\n" + "="*50)
    print("PORTFOLIO SUMMARY")
    print("="*50)
    
    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        stock_value = price * quantity
        total_value += stock_value
        print(f"{stock}: {quantity} shares × ${price} = ${stock_value:.2f}")
    
    print("-" * 50)
    print(f"TOTAL INVESTMENT: ${total_value:.2f}")
    print("="*50)
    
    return total_value

def save_portfolio_to_file(stock_prices, portfolio, total_value):
    if not portfolio:
        print("Cannot save empty portfolio!")
        return
    
    filename = input("Enter filename to save portfolio (without extension): ").strip()
    if not filename:
        filename = "my_portfolio"
    
    # Save to text file
    txt_filename = f"{filename}.txt"
    try:
        with open(txt_filename, 'w') as file:
            file.write("STOCK PORTFOLIO TRACKER\n")
            file.write("=" * 40 + "\n")
            
            for stock, quantity in portfolio.items():
                price = stock_prices[stock]
                stock_value = price * quantity
                file.write(f"{stock}: {quantity} shares × ${price} = ${stock_value:.2f}\n")
            
            file.write("-" * 40 + "\n")
            file.write(f"TOTAL INVESTMENT: ${total_value:.2f}\n")
        
        print(f"✓ Portfolio saved to {txt_filename}")
        
    except Exception as e:
        print(f"Error saving file: {e}")

def main():
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 135,
        "MSFT": 330,
        "AMZN": 145
    }
    
    portfolio = {}
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == '1':
            add_stocks_to_portfolio(stock_prices, portfolio)
        
        elif choice == '2':
            total_value = calculate_total_investment(stock_prices, portfolio)
        
        elif choice == '3':
            if portfolio:
                total_value = calculate_total_investment(stock_prices, portfolio)
                save_portfolio_to_file(stock_prices, portfolio, total_value)
            else:
                print("Please add stocks to your portfolio first!")
        
        elif choice == '4':
            print("Thank you for using Stock Portfolio Tracker!")
            break
        
        else:
            print("Invalid choice! Please enter 1-4.")

if __name__ == "__main__":
    main()
