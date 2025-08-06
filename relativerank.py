def findRelativeRanks(score):
    rank = {s: i for i, s in enumerate(sorted(score, reverse=True))}
    medals = ["Gold Medal", "Silver Medal", "Bronze Medal"]
    return [medals[rank[s]] if rank[s] < 3 else str(rank[s]+1) for s in score]

print(findRelativeRanks([10,3,8,9,4]))  
