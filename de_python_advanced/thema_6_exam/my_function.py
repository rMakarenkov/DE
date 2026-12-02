def is_valid_brackets(formula: str) -> bool:
    parentheses = {
        '[': ']',
        '(': ')'
    }
    if formula.count('(') != formula.count(')') or formula.count('[') != formula.count(']'):
        return False
    my_stack = []
    for char in formula:
        if char in parentheses:
            my_stack.append(char)
        elif char in parentheses.values():
            my_stack.pop()
    if my_stack:
        return False

    return True


print(is_valid_brackets('2*(3*(z+4)+5*(10+x))'))  # True
print(is_valid_brackets('2*3*(z+4)+5*(10+x))'))  # False
print(is_valid_brackets('((((((2+x)*y+1)/10+20)*2-1)*2+1)*10-z)'))  # True
print(is_valid_brackets('((((((2+x)*y+1)/10+20)*2-1)*2+1)*10-z'))  # False
print(is_valid_brackets('[2,3] + [2.5,5]'))  # True
print(is_valid_brackets('[2,3] + 2.5,5]'))  # False
print(is_valid_brackets('[[23+x]*2+10*(3+z)-1]'))  # True
print(is_valid_brackets('[23+x]*2+10*(3+z)-1]'))  # False
