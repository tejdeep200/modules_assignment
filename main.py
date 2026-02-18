
import math_utils
from math_utils import square

import string_utils


import shop_package.discount as disc
from shop_package.billing import calculate_total, apply_tax


print("Add:", math_utils.add(10, 5))
print("Subtract:", math_utils.subtract(10, 5))
print("Square:", square(6))


text = "python modules and packages"
print("Capitalized:", string_utils.capitalize_words(text))
print("Reversed:", string_utils.reverse_string(text))
print("Word Count:", string_utils.word_count(text))


print("Discounted Price:", disc.apply_discount(1000, 10))
print("Flat Discount Price:", disc.flat_discount(1000))


prices = [100, 200, 300]
total = calculate_total(prices)
print("Total Bill:", total)
print("Total with Tax:", apply_tax(total))
