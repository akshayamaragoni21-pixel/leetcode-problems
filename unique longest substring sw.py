s = input()
i = 0
j = 0
mx = 0
d = {}

while j < len(s):
    if s[j] not in d:
        d[s[j]] = 1
        mx = max(mx, j-i+1)
        j += 1
    else:
        d.pop(s[i])
        i += 1

print(mx)
