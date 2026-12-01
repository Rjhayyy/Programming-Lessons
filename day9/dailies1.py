#Your task: Count how many times the number 2 appears in the list.
numbers = [2, 5, 2, 8, 2, 3, 5, 2, 9]
result = []

for num in numbers:
    if num == 2:
        result.append(num)
print(len(result))