from math import prod

def find_top_or_bottom_k(input, k=3, find_top=True):
  # grab the set of all unique vals in array
  input_set = list(set(input))
  tracker = {num: input.count(num) for num in input_set} # tracking the frequency for the numbers

  if find_top:
    # sort greatest to least
    result = [key for key, _ in sorted(tracker.items(), key=lambda item:item[1],  reverse=True)]
  else:
    # sort least to greatest
    result = [key for key, _ in sorted(tracker.items(), key=lambda item:item[1])]

  return result[:k]

def main():
  # quick test with the output they gave me
  test_input = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]
  k = 3 # want the top 3 in this case
  test_result_arr = find_top_or_bottom_k(test_input, k)
  print(f"The test array with top {k} most frequent numbers is {test_result_arr}")
  print(f"Multiplying the yop {k} numbers gives {prod(test_result_arr)}")

  # now let's get to the real deal
  with open("./day1-input.txt", "r") as file:
    numbers_arr_input = []
    for num_on_line in file:
      numbers_arr_input.append(int(num_on_line))

    # my answers
    print(f"Part 1 puzzle answer (using top {k})= {prod(find_top_or_bottom_k(numbers_arr_input, k))}") # want the top 3
    print(f"Part 2 puzzle answer (using bottom {k}) = {prod(find_top_or_bottom_k(numbers_arr_input, k, False))}") # want the bottom 3


if __name__ == "__main__":
    main()
