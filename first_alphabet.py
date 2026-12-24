words=["banana","apple","mango","cherry"]
if len(words)==0:
    print("Empyt")
else:
    first=words[0]
    for word in words:
        if word<first:
            first=word
    print(first)