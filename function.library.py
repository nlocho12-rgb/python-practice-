def get_even_numbers(limit):
	result = []
	for num in range(2, limit + 1, 2):
		result.append(num)
	return result

def get_odd_numbers(limit):
	result = []
	for num in range(1, limit + 1, 2):
		result.append(num)
	return result

def is_prime(n):
	if n < 2:
		return False
	for i in range(2, int(n ** 0.5) + 1):
		if n % i == 0:
			return False
	return True

def generate_primes(count):
	result = []
	num = 2
	while len(result) < count:
		if is_prime(num):
			result.append(num)
		num += 1
	return result

def divisibility_sequence(divisor, count):
	result = []
	for i in range(1, count + 1):
		result.append(divisor * i)
	return result

def arithmetic_sequence(first_term, common_diff, count):
	result = []
	current = first_term
	for i in range(count):
		result.append(current)
		current = current + common_diff
	return result

def geometric_sequence(first_term, common_ratio, count):
	result = []
	current = first_term
	for i in range(count):
		result.append(current)
		current = current * common_ratio
	return result

def square_numbers(count):
	result = []
	for num in range(1, count + 1):
		result.append(num ** 2)
	return result

def cubic_numbers(count):
	result = []
	for num in range(1, count + 1):
		result.append(num ** 3)
	return result

def display_pattern(title, pattern):
	print()
	print("=" * 50)
	print(f" {title}")
	print("=" * 50)
	for i, value in enumerate(pattern, start=1):
		print(f" Term {i:>2}: {value}")
	print()
	arrows = " -> ".join(str(n) for n in pattern)
	print(f" Sequence: {arrows}")
	print("=" * 50)
	print()














