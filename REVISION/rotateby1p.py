"""Right rotate by one place then print the first element"""

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9]
nums[:] = nums[-1:] + nums[:-1]
hello = nums[:]
print(hello[0])
