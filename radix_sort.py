# This is not the most performant way to do radix sort,
# but I wanted to play around with it so that I understand it better
# here: https://www.geeksforgeeks.org/python/python-program-for-radix-sort/
# is the OG code that I worked off of.


def countingSort(arr, exp1):

    # The output array elements that will have sorted arr

    # initialize count dict
    count = {}  # This can be thought of like the number of buckets or "base" you are counting in.
    for i in range(0, 10):
        count[i] = []
    print(count)
    # count: {0: [], 1: [], 2: [], 3: [], 4: [], 5: [], 6: [], 7: [], 8: [], 9: []}

    # This directly appends the number in the array to the proper list
    # Example: if i = 12345, and exp1 = 100
    # count[3] = [12345]
    for i in arr:
        index = int(i / exp1)  # int(12345/100) = 123
        count[((index) % 10)].append(i)  # 123 % 10 = 3
        # count[3].append(12345)
        # count: {0: [], 1: [], 2: [], 3: [12345], 4: [], 5: [], 6: [], 7: [], 8: [], 9: []}

    # Build the output array
    arr = []
    for _, v in count.items():
        arr.extend(v)

    return arr


# Method to do Radix Sort
def radixSort(arr):

    # Find the maximum number to know number of digits
    max1 = max(arr)  # 802

    # Do counting sort for every digit. Note that instead
    # of passing digit number, exp is passed. exp is 10^i
    # where i is current digit number

    exp = 1  # what digit to start with (ones place)
    while (
        max1 // exp > 0
    ):  # while the biggest number, divided by the place you are currently looking in, is greater than 0
        # 802/1 = 802, /10 = 80, /100 = 8, /1000 = 0(it rounds down to the nearest int)
        arr = countingSort(arr, exp)
        exp *= 10
    return arr


# Driver code


# Driver code
arr = [
    2455874250,
    3208785550,
    708004231,
    4262175363,
    524551384,
    2783252676,
    4128083486,
    2741345687,
    3138341887,
    1958405927,
]

print(radixSort(arr))
