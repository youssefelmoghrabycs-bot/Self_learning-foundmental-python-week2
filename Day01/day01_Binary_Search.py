print("=== Binary Search Algorithm ===")

numbers = [3, 4, 5, 7, 8, 10, 12]

target = int(input("Enter the number you want to search for: "))

start_idx = 0
end_idx = len(numbers) - 1 #last index of the list



while start_idx <= end_idx:
    mid_idx = start_idx + (end_idx - start_idx) // 2

    if target == numbers[mid_idx]:
        print("Number found at index ",mid_idx)
        
        break

    elif target > numbers[mid_idx]:
        start_idx = mid_idx + 1

    else:
        end_idx = mid_idx - 1

if start_idx > end_idx:
    print("Number not found")