import random
a = list(map(int, input().split()))
k = int(input())
samples = random.sample(a, k)
print("Samples:", samples)
