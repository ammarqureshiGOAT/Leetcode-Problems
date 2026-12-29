from collections import Counter
strs = ["dog","racecar","car"]
def longest_common_prefix(array):
    comb_list = []
    alt_list = []
    for i in strs:
        x = list(i)
        comb_list = comb_list + x
    count = Counter(comb_list)
    most_freq = max(count.values())
    values = [k for k, v in count.items() if v == most_freq]
    n = len(values)
    is_subset = any(comb_list[i : i + n] == values for i in range(len(comb_list) - n + 1))
    if is_subset == True:
        final = ''.join(values)
        return(f'"{final}"')
    else:
        x = '""'
        return(x)
print(longest_common_prefix(strs))
