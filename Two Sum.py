array = [3,5,2]
target = 8
for i in array:
    for x in array:
        if i == x:    
            pass
        elif (i + x) == target:
            i_actual = i
            x_actual = x
            break
print(f"[{array.index(x_actual)},{array.index(i_actual)}]")
