def maxDepth(s):
    depth = max_d = 0
    for ch in s:
        if ch == '(':
            depth += 1
            max_d = max(max_d, depth)
        elif ch == ')':
            depth -= 1
    return max_d

print(maxDepth("(1+(2*3)+((8)/4))+1")) 
