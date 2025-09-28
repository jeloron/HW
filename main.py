num = input("Enter a word, sentence or a number: ")
try:
    range1 = int(input("How many times it will repeat: "))
    sum = 0
    for i in range(1, range1 + 1):
        print(i, ".", num, sep='')
        sum += i

    print(sum)

except ValueError:
    print("You have to write A NUMBER\n")
