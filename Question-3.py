data = {'banana': 'yellow', 'apple': 'red', 'cherry': 'maroon', 'grape': 'green'}
print("Original dictionary:", data)
by_keys = dict(sorted(data.items()))
print("Sorted by keys:", by_keys)
by_values = dict(sorted(data.items(), key=lambda item: item[1]))
print("Sorted by values:", by_values)
