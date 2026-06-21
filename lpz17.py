from functools import reduce

double = lambda x: x * 2
is_negative = lambda x: x < 0
add = lambda a, b: a + b
max3 = lambda a, b, c: max(a, b, c)
get_first = lambda arr: arr[0] if arr else None

print(double(5))
print(is_negative(-3))
print(add(2, 3))
print(max3(1, 5, 3))
print(get_first([10, 20, 30]))


numbers1 = [1, 2, 3, 4, 5]
result1 = list(map(lambda x: x + 10, numbers1))
print(result1)

numbers2 = [3, 7, 2, 9, 4]
result2 = list(map(lambda x: x ** 2, numbers2))
print(result2)

letters = ["a", "b", "c"]
result3 = list(map(lambda x: x.upper(), letters))
print(result3)

names = ["Иван", "Анна", "Петр"]
result4 = list(map(lambda x: "Студент " + x, names))
print(result4)

numbers3 = [10, 20, 30, 40]
result5 = list(map(lambda x: x / 2, numbers3))
print(result5)


numbers4 = [10, 15, 20, 25, 30]
filtered1 = list(filter(lambda x: x % 5 == 0, numbers4))
print(filtered1)

words = ["кот", "собака", "ёж", "слон"]
filtered2 = list(filter(lambda x: len(x) > 3, words))
print(filtered2)

numbers5 = [-5, 3, -2, 0, 7, -1, 8]
filtered3 = list(filter(lambda x: x > 0, numbers5))
print(filtered3)

names2 = ["Анна", "Борис", "Алексей", "Виктор"]
filtered4 = list(filter(lambda x: x.startswith("А"), names2))
print(filtered4)

numbers6 = [21, 18, 25, 16, 19, 30]
filtered5 = list(filter(lambda x: x > 18, numbers6))
print(filtered5)


numbers7 = [3, 8, 5, 12, 7, 15]
combo1 = list(map(lambda x: x * 10, filter(lambda x: x % 2 == 0, numbers7)))
print(combo1)

numbers8 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
combo2 = list(map(lambda x: x ** 2, filter(lambda x: x % 2 != 0, numbers8)))
print(combo2)

numbers9 = [10, 25, 30, 45, 50, 65]
combo3 = list(map(lambda x: x / 5, filter(lambda x: x % 5 == 0, numbers9)))
print(combo3)

fruits = ["яблоко", "груша", "арбуз", "дыня"]
combo4 = list(map(lambda x: "сладкий " + x, filter(lambda x: x[0] in "аеёиоуыэюя", fruits)))
print(combo4)

numbers10 = [100, 150, 200, 250, 300]
combo5 = list(map(lambda x: x - 50, filter(lambda x: x > 200, numbers10)))
print(combo5)


numbers11 = [2, 3, 4, 5]
product = reduce(lambda a, b: a * b, numbers11)
print(product)

numbers12 = [7, 3, 9, 2]
maximum = reduce(lambda a, b: a if a > b else b, numbers12)
print(maximum)

numbers13 = [10, 20, 30, 40, 50]
total = reduce(lambda a, b: a + b, numbers13)
print(total)

words2 = ["Я", "люблю", "Python"]
sentence = reduce(lambda a, b: a + " " + b, words2)
print(sentence)

numbers14 = [5, 10, 15, 20]
import math
gcd_result = reduce(lambda a, b: math.gcd(a, b), numbers14)
print(gcd_result)

factorial = reduce(lambda a, b: a * b, [1, 2, 3, 4, 5])
print(factorial)


data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

total1 = 0
for x in data:
    if x % 2 == 0:
        total1 += x ** 2
print(total1)

total2 = reduce(lambda a, b: a + b, map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, data)))
print(total2)

total3 = sum(x ** 2 for x in data if x % 2 == 0)
print(total3)


products = [
    {"name": "Хлеб", "price": 50},
    {"name": "Молоко", "price": 80},
    {"name": "Сыр", "price": 350},
    {"name": "Колбаса", "price": 450},
]

cheap_products = list(filter(lambda p: p["price"] < 1000, products))
discounted = list(map(lambda p: {"name": p["name"], "price": p["price"] * 0.9}, cheap_products))
print(discounted)