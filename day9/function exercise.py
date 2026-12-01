def emoji_converter(output):
    words = output.split(' ')

    emoji= {
        ":)": "😃",
        ":(": "😭"
    }
    output = ""
    for result in words:
        output += emoji.get(result, result) + " "
    return output

message = input(">")
print(emoji_converter(message))