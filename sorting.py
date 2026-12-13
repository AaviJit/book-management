# Merge two sorted lists using two pointers (no sort function)

a = list(map(int, input("List A: ").split()))
b = list(map(int, input("List B: ").split()))

i = 0
j = 0
merged = []

while i < len(a) and j < len(b):
    if a[i] <= b[j]:
        merged.append(a[i])
        i += 1
    else:
        merged.append(b[j])
        j += 1

# add the remaining items
while i < len(a):
    merged.append(a[i])
    i += 1
while j < len(b):
    merged.append(b[j])
    j += 1

print("Merged:", *merged)

# Time complexity : O(n + m)
# Space complexity: O(n + m)