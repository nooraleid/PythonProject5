def count_unique_words(filename):
    words = []


    f = open(filename)


    for line in f:
        line = line.lower()
        line_words = line.split()


        for word in line_words:
            word = word.strip(".,!?;:\"()[]")
            words.append(word)


    f.close()


    unique_words = set(words)


    return len(unique_words)




book1 = "book1.txt"
book2 = "book2.txt"


count1 = count_unique_words(book1)
count2 = count_unique_words(book2)


print("Unique words in book 1:", count1)
print("Unique words in book 2:", count2)


if count1 > count2:
    print("Book 1 has more unique words.")
elif count2 > count1:
    print("Book 2 has more unique words.")
else:
    print("Both books have the same number of unique words.")


