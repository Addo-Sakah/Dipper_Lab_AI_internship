def romanToInt(s):
    conversion = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    value = 0
    roman_nums = []
    for i in s:
        roman_nums.append(i)
    print(len(roman_nums) - 1)
    for j in range(0, len(roman_nums)):
        if j+1<=len(roman_nums):
            if conversion[roman_nums[j]] < conversion[roman_nums[j+1]]:
                value += conversion[roman_nums[j]]
            elif conversion[roman_nums[j]] > conversion[roman_nums[j + 1]]:
                value += (conversion[j] - conversion[j+1])
    print(value)
romanToInt("III")