def greet(name):
    return f"Hello, {name}!"

def call_func(func, value):
    return func(value)

# Passing 'greet' as a first-class function
result = call_func(greet, "Alice")
print(result)  # Output: Hello, Alice!