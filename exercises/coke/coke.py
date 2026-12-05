coke_price = 50
allowed_coin = [5, 10, 25]
user_input = None
amount_received = 0
while amount_received < coke_price:
    price = input('Enter coin number(Any of [5, 10, 25]): ')
    try:
        price = int(price)
        if price not in allowed_coin:
            print(f"Coin inputed '{price}' is not allowed. Try any of [5, 10, 25]")
        else:
            amount_received += price
            remaining_amount = coke_price - amount_received
            message = f"""
Amount Paid: ${amount_received}
Remaining Amount: ${remaining_amount}
            """
            if remaining_amount <= 0:
                print('Payment Successful'.upper())
                if remaining_amount == 0:
                    ...
                else:
                    print(f"Your change is ${abs(remaining_amount)}".upper())
                break
            else:
                print(message)
                continue
    except ValueError:
        print(f"Coin inputed '{price}' is not allowed. Try any of [5, 10, 25]")