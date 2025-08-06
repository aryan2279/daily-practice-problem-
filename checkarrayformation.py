def canFormArray(arr, pieces):
    mapping = {p[0]: p for p in pieces}
    i = 0
    while i < len(arr):
        if arr[i] not in mapping:
            return False
        for num in mapping[arr[i]]:
            if arr[i] != num:
                return False
            i += 1
    return True

print(canFormArray([85], [[85]])) 
