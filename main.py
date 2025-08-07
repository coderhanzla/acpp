def find_substrings(s):
    n = len(s)
    substrings = []
    for i in range(n):
        for j in range(i + 1, n + 1):
            substrings.append(s[i:j])
    return substrings

string = input("Enter a string: ")
result = find_substrings(string)
for sub in result:
    print(sub)
