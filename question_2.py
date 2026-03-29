
def find_median(numbers: list) -> float:
    sorted_numbers = sorted(numbers)
    if len(sorted_numbers) % 2 != 0:
        return float(sorted_numbers[len(sorted_numbers) // 2])
    else:
         return float((sorted_numbers[len(sorted_numbers) // 2] + sorted_numbers[len(sorted_numbers) // 2 - 1])/2)

numbers = [3,1,4,1,5]
print(find_median(numbers))
numbers = [7,2,10,9]
print(find_median(numbers))
numbers = [42]
print(find_median(numbers))