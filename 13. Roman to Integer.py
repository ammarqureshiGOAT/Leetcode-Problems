s = (input("Enter Roman Number:"))
dic_char = {
    'I' :  1,
    'V' :  5,
    'X' :  10,
    'L' :  50,
    'C' :  100,
    'D' :  500,
    'M' :  1000,
}
list_S = list(s)
if list_S[0] == "I" and list[1] == "V":
    print(4)
elif list_S[0] == "I" and list[1] == "X":
    print(9)
elif list_S[0] == "X" and list[1] == "L":
    print(40)
elif list_S[0] == "X" and list[1] == "C":
    print(90)
elif list_S[0] == "C" and list[1] == "D":
    print(400)
elif list_S[0] == "C" and list[1] == "M":
    print(900)
else:
    total = sum(dic_char.get(item, 0) for item in list_S)
    print(total)





