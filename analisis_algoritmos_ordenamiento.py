import time
import random
import matplotlib.pyplot as plt
import seaborn as sns


def insertion_sort(nums):
    for idx in range(1, len(nums)):
        current_val = nums[idx]
        pos = idx - 1
        while pos >= 0 and nums[pos] > current_val:
            nums[pos + 1] = nums[pos]
            pos -= 1
        nums[pos + 1] = current_val
    return nums


def merge_sequences(left_half, right_half):
    merged = []
    i = j = 0

    while i < len(left_half) and j < len(right_half):
        if left_half[i] <= right_half[j]:
            merged.append(left_half[i])
            i += 1
        else:
            merged.append(right_half[j])
            j += 1

    merged.extend(left_half[i:])
    merged.extend(right_half[j:])

    return merged


def merge_sort(nums):
    if len(nums) <= 1:
        return nums

    pivot = len(nums) // 2
    left_half = merge_sort(nums[:pivot])
    right_half = merge_sort(nums[pivot:])

    return merge_sequences(left_half, right_half)


def benchmark_runtime(size):
    nums = list(range(size))
    random.shuffle(nums)
    copy_nums = nums.copy()

    is_start = time.time()
    insertion_sort(nums)
    is_end = time.time()

    ms_start = time.time()
    merge_sort(copy_nums)
    ms_end = time.time()

    print(f"Insertion Sort: {is_end - is_start:.6f} seconds")
    print(f"Merge Sort: {ms_end - ms_start:.6f} seconds")

    return is_end - is_start, ms_end - ms_start


if __name__ == "__main__":
    input_sizes = [10, 50, 100, 200, 500, 1000, 5000]
    is_times = []
    ms_times = []

    for n in input_sizes:
        is_elapsed, ms_elapsed = benchmark_runtime(n)
        is_times.append(is_elapsed)
        ms_times.append(ms_elapsed)

    sns.lineplot(x=input_sizes, y=is_times, label="Insertion Sort", marker="o")
    sns.lineplot(x=input_sizes, y=ms_times, label="Merge Sort", marker="o")
    plt.xlabel("Input size (N)")
    plt.ylabel("Elapsed time (s)")
    plt.title("Time complexity analysis of sorting algorithms")
    plt.grid(True)
    plt.show()