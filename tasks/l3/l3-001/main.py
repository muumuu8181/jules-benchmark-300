def get_average(numbers):
    total = sum(numbers)
    return total / len(numbers)

def get_median(numbers):
    sorted_nums = sorted(numbers)
    mid = len(sorted_nums) // 2
    return sorted_nums[mid]

if __name__ == "__main__":
    print(get_average([10, 20, 30]))
    print(get_median([3, 1, 2]))
