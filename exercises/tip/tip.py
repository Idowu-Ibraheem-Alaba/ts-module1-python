price = input('Enter Meal Cost: ')
percentage = input('Enter Tip Percentage(e.g 20, 30 etc): ')

try:
    price = float(price)
    try:
        percentage = float(percentage)
        percentage_price = (price * percentage)/100
        msg = f"""
Price: ${price}
Tip Percentage: {percentage}%
Leave: ${percentage_price}
        """

        print(msg)
    except ValueError:
        price(f"Inputed tip percentage {percentage} not valid percentage.")


except ValueError:
    print(f"Inputed price {price} not an valid meal price.")