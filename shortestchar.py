def shortestToChar(s, c):
    res = []
    prev = float('-inf')
    for i, ch in enumerate(s):
        if ch == c:
            prev = i
        res.append(i - prev)
    
    prev = float('inf')
    for i in range(len(s)-1, -1, -1):
        if s[i] == c:
            prev = i
        res[i] = min(res[i], prev - i)
    return res

print(shortestToChar("loveleetcode", "e"))  def shortestToChar(s, c):
    res = []
    prev = float('-inf')
    for i, ch in enumerate(s):
        if ch == c:
            prev = i
        res.append(i - prev)
    
    prev = float('inf')
    for i in range(len(s)-1, -1, -1):
        if s[i] == c:
            prev = i
        res[i] = min(res[i], prev - i)
    return res

print(shortestToChar("loveleetcode", "e")) 

