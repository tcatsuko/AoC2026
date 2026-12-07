from itertools import product
f = open('aoc05.txt','rt')
raw_input = []
for line in f:
    raw_input += [line.strip()]
f.close()
buttons_raw = raw_input[0]
buttons = buttons_raw.split(' ')
...

def update_display(display, button):
    button = button[1:-1]
    if len(button) == 1:
        # This is a digit
        if display == '0':
            display = button
        else:
            display += button
    else:
        if button[0] == '*':
            display = str(int(display) * int(button[1]))
        elif button[0] == '/':
            display = str(int(display) // int(button[1]))
        elif button[1] == '-':
            display = display.replace(button[0], button[3])
        elif button[0] == 'o':
            display = str(format(int(display), 'o'))
        elif button[0] == 'b':
            if len(display) == 1:
                display = '0'
            else:
                display = display[:-1]
    if len(display) <= 4:
        return display
    else:
        return '0'

numbers = set()
# 1 button press
combinations = [x for x in product(buttons, repeat = 1)]
for combination in combinations:
    display = '0'
    for button in combination:
        display = update_display(display, button)
    numbers.add(display)
# 2 button presses
combinations = [x for x in product(buttons, repeat = 2)]
for combination in combinations:
    display = '0'
    for button in combination:
        display = update_display(display, button)
    numbers.add(display)
# 3 button presses
combinations = [x for x in product(buttons, repeat = 3)]
for combination in combinations:
    display = '0'
    for button in combination:
        display = update_display(display, button)
    numbers.add(display)
display_ints = [int(x) for x in numbers]
part1 = sum(display_ints)
print('Part 1: ' + str(part1))

# Part 2:
# Time for some BFS!
numbers = set()
numbers.add('0')
bfs_queue = list(numbers)
while len(bfs_queue) > 0:
    current_display = bfs_queue.pop(0)
    for button in buttons:
        next_display = update_display(current_display, button)
        if next_display not in numbers:
            bfs_queue += [next_display]
            numbers.add(next_display)
display_ints = [int(x) for x in numbers]
part2 = sum(display_ints)
print('Part 2: ' + str(part2))