

def walk_pattern(input_pattern, waypoints):
  waypoint_index_dict = {letter: index for index, letter in enumerate(waypoints)}

  num_moves = 0

  current_pos = waypoints[0] # we always start at "r" for the test...flexible for any waypoint though
  for next_letter in input_pattern:
    next_pos_index = waypoint_index_dict[next_letter]
    current_pos_index = waypoint_index_dict[current_pos]

    if next_pos_index == current_pos_index:
      num_moves += len(waypoints)
    elif next_pos_index > current_pos_index:
      num_moves += (next_pos_index - current_pos_index)
    else:
      num_moves += (len(waypoints) - abs(next_pos_index - current_pos_index))

    current_pos = next_letter

  return num_moves

def sort_input(input_pattern, waypoints):
  priority_order_dict = {letter: index for index, letter in enumerate(waypoints)}
  priority_order_dict[waypoints[0]] = len(waypoints) # the first waypoiunt will have the greatest distance (changing it to reflect that)

  helper = [[] for i in range(len(waypoints))]
  for letter in input_pattern:
    letter_priority = priority_order_dict[letter]
    helper[letter_priority-1].append(letter)

  reverse_helper = ["".join(helper[list_index]) for list_index in range(len(waypoints)-1, -1, -1)] # strange... but works

  return "".join(reverse_helper)



def main():

  # part 1 tests
  print("----- TESTS (pt1)-----")
  waypoints = ["r", "o", "y", "g", "b", "v"]
  print(f"Waypoint is ---{"".join(waypoints)}-->\n\n")

  test_input = "obbvb"
  print(f"Test `robot program_1` == {test_input}")
  print(f"TOTAL DISTANCE: {walk_pattern(test_input, waypoints)}")

  test_input = "roygbv"
  print(f"Test `robot program_2` == {test_input}")
  print(f"TOTAL DISTANCE: {walk_pattern(test_input, waypoints)}")

  test_input = "vbgyor"
  print(f"Test `robot program_3` == {test_input}")
  print(f"TOTAL DISTANCE: {walk_pattern(test_input, waypoints)}")

  test_input = "vvvvvv"
  print(f"Test `robot program_4` == {test_input}")
  print(f"TOTAL DISTANCE: {walk_pattern(test_input, waypoints)}\n\n")

  # part 2 tests
  print("----- TESTS (pt2)-----")
  test_input = "rybryb"
  print(f"Test `robot program_5` == {test_input}")
  test_input = sort_input(test_input, waypoints)
  print(f"Rearranged `robot program_5` == {test_input}")
  print(f"TOTAL DISTANCE: {walk_pattern(test_input, waypoints)}")

  test_input = "vrvbvg"
  print(f"Test `robot program_6` == {test_input}")
  test_input = sort_input(test_input, waypoints)
  print(f"Rearranged `robot program_6` == {test_input}")
  print(f"TOTAL DISTANCE: {walk_pattern(test_input, waypoints)}")

  test_input = "groovyyoyo"
  print(f"Test `robot program_7` == {test_input}")
  test_input = sort_input(test_input, waypoints)
  print(f"Rearranged `robot program_7` == {test_input}")
  print(f"TOTAL DISTANCE: {walk_pattern(test_input, waypoints)}")

  test_input = "roygbvroygbvroygbv"
  print(f"Test `robot program_8` == {test_input}")
  test_input = sort_input(test_input, waypoints)
  print(f"Rearranged `robot program_8` == {test_input}")
  print(f"TOTAL DISTANCE: {walk_pattern(test_input, waypoints)}\n\n")

  # passing in the real input
  with open("./day2-input.txt" , "r") as file:
    input = file.read().strip()

    print("----- REAL INPUT (pt1)-----")
    print(f"Real `robot program_1` ==\n{input}")
    # part 1 ans
    print(f"TOTAL DISTANCE: {walk_pattern(input, waypoints)}\n\n")

    print("----- REAL INPUT (pt2)-----")
    input = sort_input(input, waypoints)
    # part 2 ans
    print(f"Rearranged `robot program_1` ==\n{input}")
    print(f"TOTAL DISTANCE: {walk_pattern(input, waypoints)}\n\n")




if __name__ == "__main__":
  main()
