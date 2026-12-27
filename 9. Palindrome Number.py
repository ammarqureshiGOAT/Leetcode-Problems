num = int(input("Enter Number:"))
if num >= 0:
    digits_listed = list(map(int, str(num)))
    list_reversed = digits_listed[::-1]
    index = 0
    for i in list_reversed: 
        if i == digits_listed[index]:
            index = index + 1
            if index == (len(digits_listed)):
                print("True")
        
        else:
            print("False")
            break
else:
    print("False")

    
    