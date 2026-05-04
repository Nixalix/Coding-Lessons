# Variables - A name/identifier which holds a value

## Variable Assignment
a = 190
b = 137
### [var_name] = [value]

## Multivariable Assignment
a, b, c, d = 9, 3, -10, 25
### [var_name1], [var_name2], [var_name3],... = [value1], [value2], [value3],...

# Operations - Addition, Subtraction, Multiplications, Exponentials, etc..

# + : Addition
# - : Subtraction
# (* : Multiplication)
# / : Float Division
# (// : Integer Division)
# abs() : Absolute
# (** : Exponentials)
# % : Remainder

# += : Addition then Assign
# -= : Subtraction then Assign
# (*= : Multiply then Assign)
# (**= : Exponented then Assign)
# /= : Float Divide then Assign

a += 9      # a = a + 9
print(a)
a -= 9      # a = a - 9
print(a)
a *= 3      # a = a * 3
print(a)
a /= 3      # a = a / 3
print(a)
a **= 3     # a = a ** 3
print(a)

# Functions
## Print - Prints value into the terminal
print(a, b, c, d)
## ",", acts as a blank space between printed variables

## Type - Checks the type of variable it is
print(type(a))

## Boolean = True, False
## Integer = any numeric value with no decimal points
## Float = any numeric value with decimal points
## None = Nothing
## String = quote, saying, name, etc.

## Basic Function Structure
### def function_name(parameters):
###     body

def calculator(a, b, c):
    total_initial = a + b
    total = total_initial
    total -= c
    return total_initial, total

first, second = calculator(1, 9, 8)
print(first)
print(second)

### Homework:
### From the Umamusume Pretty Derby Game, get a umamusume, I want to observe their stats, take the running stats and their strength stats from UmaIdle,
### Assign a variable (name, strength, running), use strength and running as a parameter
### Function named uma_change(strength_val, running_val), the function should add an extra 10 points to strength, and double the running stats
### Return it and use these lines
strength_edit, running_edit = uma_change(strength, running)
print(f"{name} has been buffed to strength {strength_edit} and running {running_edit}")