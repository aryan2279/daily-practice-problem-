def destCity(paths):
    starts = set(start for start, _ in paths)
    for _, end in paths:
        if end not in starts:
            return end

print(destCity([["London","New York"],["New York","Lima"],["Lima","Sao Paulo"]]))  
