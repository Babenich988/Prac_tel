import random
import string
def create_password(num, my_string, col):
    res = []
    for i in range(num):
        res.append(random.choice(my_string))
    password = "".join(res)
    for i in range(1, col+1):
        print(f"Ваш пароль: {password}")
        return res  # Добавлена строка возврата пароля


def pas_reliability(num):
    upper_case=any([1 if i in string.ascii_uppercase else 0 for i in num])
    lower_case = any([1 if i in string.ascii_lowercase else 0 for i in num])
    special = any([1 if i in string.punctuation else 0 for i in num])
    digits = any([1 if i in string.digits else 0 for i in num])
    length = len(num)
    if length >= 10:
        length = 1
    else:
        length = 0
    characters=[int(upper_case), int(lower_case), int(special), int(digits), length]
    summa=sum(characters)

    if summa == 1:
        return f"Неприемлемый пароль"
    if summa == 2:
        return f"Слабый пароль"
    if summa == 3:
        return f"Приемлемый пароль"
    if summa == 4:
        return f"Хороший пароль"
    if summa == 5:
        return f"Отличный пароль"



lower=string.ascii_lowercase
upper=string.ascii_uppercase
number=string.digits
symbol=string.punctuation
my_string = lower + upper + number + symbol


num = int(input("Введите число для длины пароля(рекомендованное значение для ввода начиная с 10 символов ради генерирования более надежного пароля): "))
col=int(input("Введите количество паролей, которое вы хотите создать: "))
if num < 10:
    num1 = int(input("Вы точно уверены, что хотите сгенерировать пароль данной размерности? Если вы уверены, введите еще раз ваше значение, в противном случаи введите новое число: "))
    if num1 < 10:
        for i in range(1, col + 1):
            print()
            print()
            password = create_password(num, my_string, col)
            reliability = pas_reliability(password)
            print(f"Надежность пароля: {reliability}")
    else:
        for i in range(1, col + 1):
            print()
            print()
            password = create_password(num1, my_string, col)
            reliability = pas_reliability(password)
            print(f"Надежность пароля: {reliability}")
else:
    for i in range(1, col+1):
        print()
        print()
        password = create_password(num, my_string, col)
        reliability = pas_reliability(password)
        print(f"Надежность пароля: {reliability}")

