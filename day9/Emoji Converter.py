message = input(">")
words = message.split(' ')

emoji= {
    ":)": "😃",
    ":(": "😭"
}
output = ""
for result in words:
    output += emoji.get(result, result) + " "
print(output)