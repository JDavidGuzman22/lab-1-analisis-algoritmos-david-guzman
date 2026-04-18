import random
import time
import matplotlib.pyplot as plt
import seaborn as sns


def find_crossing_peak(sequence, start, pivot, end):
    best_left_total = float("-inf")
    running_total = 0
    left_boundary = pivot
    for i in range(pivot, start - 1, -1):
        running_total += sequence[i]
        if running_total > best_left_total:
            best_left_total = running_total
            left_boundary = i

    best_right_total = float("-inf")
    running_total = 0
    right_boundary = pivot + 1
    for j in range(pivot + 1, end + 1):
        running_total += sequence[j]
        if running_total > best_right_total:
            best_right_total = running_total
            right_boundary = j

    return left_boundary, right_boundary, best_left_total + best_right_total


def recursive_peak_segment(sequence, start, end):
    if start == end:
        return start, end, sequence[start]

    pivot = (start + end) // 2

    left_start, left_end, left_total = recursive_peak_segment(sequence, start, pivot)
    right_start, right_end, right_total = recursive_peak_segment(sequence, pivot + 1, end)
    cross_start, cross_end, cross_total = find_crossing_peak(sequence, start, pivot, end)

    if left_total >= right_total and left_total >= cross_total:
        return left_start, left_end, left_total
    elif right_total >= left_total and right_total >= cross_total:
        return right_start, right_end, right_total
    else:
        return cross_start, cross_end, cross_total


def exhaustive_peak_segment(sequence):
    peak_sum = float("-inf")
    segment_start = 0
    segment_end = 0
    for i in range(len(sequence)):
        cumulative = 0
        for j in range(i, len(sequence)):
            cumulative += sequence[j]
            if cumulative > peak_sum:
                peak_sum = cumulative
                segment_start = i
                segment_end = j
    return segment_start, segment_end, peak_sum


def benchmark_runtime(size):
    nums = list(range(-size, size))
    random.shuffle(nums)
    copy_nums = nums.copy()

    dc_start = time.time()
    s1, e1, total1 = recursive_peak_segment(nums, 0, len(nums) - 1)
    dc_end = time.time()
    print(f"Divide and conquer peak subarray: {nums[s1:e1+1]} with sum {total1}")

    bf_start = time.time()
    s2, e2, total2 = exhaustive_peak_segment(copy_nums)
    bf_end = time.time()
    print(f"Brute force peak subarray: {copy_nums[s2:e2+1]} with sum {total2}")

    print(f"Divide and conquer: {dc_end - dc_start:.2f} seconds")
    print(f"Brute force: {bf_end - bf_start:.2f} seconds")

    return dc_end - dc_start, bf_end - bf_start


if __name__ == "__main__":
    dc_times = []
    bf_times = []
    input_sizes = [10, 50, 100, 200, 500, 1000]

    for n in input_sizes:
        dc_elapsed, bf_elapsed = benchmark_runtime(n)
        dc_times.append(dc_elapsed)
        bf_times.append(bf_elapsed)

    sns.lineplot(x=input_sizes, y=dc_times, label="Divide and conquer", marker="o")
    sns.lineplot(x=input_sizes, y=bf_times, label="Brute force", marker="o")

    plt.xlabel("Input size (N)")
    plt.ylabel("Elapsed time (s)")
    plt.title("Time complexity analysis of the maximum subarray problem")
    plt.grid(True)
    plt.legend()
    plt.show()