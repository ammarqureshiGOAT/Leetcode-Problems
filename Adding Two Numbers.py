l1 = [9,9,9,9,9,9,9]
l2 = [9,9,9,9]
l1_rev = int("".join(map(str, (l1[::-1]))))
l2_rev = int("".join(map(str, (l2[::-1]))))
l3 = l1_rev + l2_rev
list = [int(d) for d in str(l3)]
list.reverse()
print(list)
