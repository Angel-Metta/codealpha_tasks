

stocksAvailable={
    'MTN': 450,
    'ASO': 23,
    'UBA': 40,

}
#list out stocks
print(stocksAvailable)

portfolio={}

print(' Welcome to your atock portfolio tracker')
print('the available stocks are:', ','.join(stocksAvailable.keys()))

#choose stocks and the value
while True:
    stockName= input('enter what you want to buy:').upper()
    if stockName not in stocksAvailable:
        print('this stocks isnt available')
        print(stocksAvailable)
        continue

    try:
        quantity = int(input( f'enter quantity of {stockName} you want to buy:'))
        if quantity<1:
            print('you cant buy less than ONE stock')
    except ValueError:
        print('not a number')

    other_buy= input('do you want to buy more stocks YES OR NO:').upper()
    if other_buy != 'YES':
        print('GOODBYE!!')
        break

    portfolio[stockName] = portfolio.get(stockName,0) + quantity

#calculate total investment
total_investment=0
for stock, quantity in portfolio.items() :
    stockTotalValue= stocksAvailable[stock]* quantity
    total_investment += stockTotalValue
    print(f'{stock}:{quantity} shares x {stocksAvailable[stock]} naira = {stockTotalValue}naira')

#saving the portfolio in a portfolia
portfolio_file = input('\ndo you want to save portfolio file: ').upper()
if portfolio_file== 'YES':
    filename='portfolio.txt'
    with open(filename,'w') as f:
        f.write('your portfolio:\n')
        for stock, qty in portfolio.items():
            stock_value = stocksAvailable[stock] * qty
            f.write(f"{stock}: {qty} shares x ${stocksAvailable[stock]} = ${stock_value}\n")
        f.write(f"\nTotal Investment Value: ${total_investment}\n")
    print(f"Portfolio saved to {filename}")

print('\nThank you for using the Portfolio')
