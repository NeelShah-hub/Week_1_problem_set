
def unique_elements(arr):

    seen = set()
    unique = []

    for item in arr:
        if item not in seen:
            seen.add(item)
            unique.append(item)

    return unique        



arr = list(map(int,input("Enter elements :").split()))

result = unique_elements(arr)

print("Unique elements are: ",result)