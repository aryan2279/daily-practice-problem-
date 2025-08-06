def countMatches(items, ruleKey, ruleValue):
    index = {"type": 0, "color": 1, "name": 2}
    return sum(item[index[ruleKey]] == ruleValue for item in items)

print(countMatches([["phone","blue","pixel"],["computer","silver","lenovo"]], "color", "silver"))  
