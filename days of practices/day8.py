#Fibonacci Number

def fib(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1

    a = 0
    b = 1

    for i in range(2, n + 1):
        c = a + b
        a = b
        b = c

    return b
n = 7
print("n =", n)
print("Fibonacci Number =", fib(n))

#Climbing Stairs

def climbStairs(n):
    if n == 1:
        return 1
    if n == 2:
        return 2

    first = 1
    second = 2

    for i in range(3, n + 1):
        third = first + second
        first = second
        second = third

    return second
n = 5
print("Number of Steps:", n)
print("Ways to Climb:", climbStairs(n))

#Generate Parantheses

def generateParenthesis(n):
    result = []

    def backtrack(s, open_count, close_count):
        if len(s) == 2 * n:
            result.append(s)
            return

        if open_count < n:
            backtrack(s + "(", open_count + 1, close_count)

        if close_count < open_count:
            backtrack(s + ")", open_count, close_count + 1)

    backtrack("", 0, 0)
    return result
n = 3
print("Input:", n)
print("Output:", generateParenthesis(n))