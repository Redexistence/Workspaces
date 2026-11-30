t = int(input())

for _ in range(t):
	n, k = map(int, input().split())
	r = input().strip()

	# c[i] = [number of 1 bits in chain, size of chain]
	c = [[0, 1] for _ in range(k)]

	# Build the chains using the XOR property
	b = [False] * n  # initialize full length, first k bits are '0'

	for i in range(n - k):
		b[k + i] = b[i] ^ (r[i] == "1") ^ (r[i + 1] == "1")
		c[i % k][0] += b[k + i]
		c[i % k][1] += 1

	# Compute minimum number of ones
	m = float("inf")
	count = 0
	p = False
	for ones, length in c:
		count += min(ones, length - ones)
		m = min(m, abs(2 * ones - length))
		p ^= ones >= length - ones
	if p != (r[0] == "1"):
		count += m
	print(count, end=" ")

	# Compute maximum number of ones
	m = float("inf")
	count = 0
	p = False
	for ones, length in c:
		count += max(ones, length - ones)
		m = min(m, abs(length - 2 * ones))
		p ^= 2 * ones <= length
	if p != (r[0] == "1"):
		count -= m
	print(count)