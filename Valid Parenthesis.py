s = "(())"
s = list(s)
dict = {"(":")",
        "{":"}",
        "[":"]"}
counter = 0
for i in s:
    for x in s:
        if s.index(i) >= s.index(x):
            pass
        elif (dict.get(i)) == x and (s.index(i) < s.index(x)):
            if (s.index(x) - s.index(i)) == 1 or ((s.index(x) - s.index(i)) % 2) == 1:
                counter += 1
                break

if counter == 0:
    print("false")
else:
    print("true")