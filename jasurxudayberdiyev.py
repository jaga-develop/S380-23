def check_year(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return "Високосный"
    else:
        return "Невисокосный"

n = int(input("Введите год: "))
print(check_year(n))