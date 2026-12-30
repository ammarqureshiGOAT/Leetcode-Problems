arr = ["aaa","aa","a"]
k = 4
dis_arr = []
for i in arr:
    counter = 0
    for x in arr:
        if x == i:
            counter = counter + 1
    if counter == 1:
        dis_arr = dis_arr + [i]
k = k - 1
if k > (len(dis_arr)):
    print('""')
else:
    try:
        print(f'"{dis_arr[k]}"')
    except IndexError:
        print('""')