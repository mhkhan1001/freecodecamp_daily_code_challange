# Vowel Balance
# Given a string, determine whether the number of vowels in the first half of the string is equal to the number of vowels in the second half.

# The string can contain any characters.
# The letters a, e, i, o, and u, in either uppercase or lowercase, are considered vowels.
# If there's an odd number of characters in the string, ignore the center character.

# Tests
# Passed:1. is_balanced("racecar") should return True.
# Passed:2. is_balanced("Lorem Ipsum") should return True.
# Passed:3. is_balanced("Kitty Ipsum") should return False.
# Passed:4. is_balanced("string") should return False.
# Passed:5. is_balanced(" ") should return True.
# Passed:6. is_balanced("abcdefghijklmnopqrstuvwxyz") should return False.
# Passed:7. is_balanced("123A#b!E&*456-o.U") should return True.

#*******************************  CODE  ************************************************************************
def is_balanced(s):
    left_count = 0
    right_count = 0
    vowels = "aeiouAEIOU"
    length_of_s = len(s)
    print(length_of_s)
    if length_of_s % 2 == 0:
        left_s = s[:(length_of_s//2)]         # Slices the string upto the middle
        right_s = s[(length_of_s//2):]        # Slices the string after the middle
    else:
        left_s = s[:((length_of_s // 2))]        # floor division
        right_s = s[((length_of_s // 2)+1):]    # floor division  and Omission of center character
      
    for char in left_s:
        if char in vowels:
            left_count += 1
    for char in right_s:
        if char in vowels:
            right_count +=1

    if left_count == right_count:
        print("True: balanced string")
        return True
    else:
        print("False: unbalanced String")    
        return False
