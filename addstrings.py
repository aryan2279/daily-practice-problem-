def addStrings(num1, num2):
    carry = 0
    res = []
    i, j = len(num1)-1, len(num2)-1
    while i >= 0 or j >= 0 or carry:
        d1 = int(num1[i]) if i >= 0 else 0
        d2 = int(num2[j]) if j >= 0 else 0
        carry, digit = divmod(d1 + d2 + carry, 10)
        res.append(str(digit))
        i, j = i-1, j-1
    return ''.join(reversed(res))

print(addStrings("456", "77"))  
