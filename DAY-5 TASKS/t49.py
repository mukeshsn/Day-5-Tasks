a = list(map(float, input().split()))
mean = sum(a) / len(a)
variance = 0
for i in a:
    variance += (i - mean) ** 2
variance /= len(a)
print("Variance:", variance)
