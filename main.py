def allsubstring(input_string):
    length = len(input_string)
    substrings = []
    for i in range(length):
        for j in range(i + 1, length + 1):
            substrings.append(input_string[i:j])
    return substrings

input= int(input("Enter the number of strings: "))
all_strings = allsubstring(input)
print(all_strings)