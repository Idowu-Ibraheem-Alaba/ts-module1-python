from multiprocessing import Value


fraction = input('Enter fraction (e.g. 1/4):    ')
try:
    slash_count = fraction.count('/')
    if slash_count != 1:
        raise ValueError
    else:
        numerator = fraction[:fraction.find('/')].strip()
        denominator = fraction[fraction.find('/')+1:].strip()
        if isinstance(eval(numerator), int) and isinstance(eval(denominator), int):
            if eval(denominator) == 0:
                raise ZeroDivisionError
            else:
                percent = (int(numerator)/int(denominator)) * 100
        else:
            raise ValueError
except ZeroDivisionError:
    print(f"Can't divide by zero in '{fraction}'.")
except ValueError:
    print(f"The fraction '{fraction}' is not a valid fraction.")
else:
    if percent <= 1:
        print('E')
    elif percent >=99:
        print('F')
    else:
        print(f"{round(percent, 3)}%")

