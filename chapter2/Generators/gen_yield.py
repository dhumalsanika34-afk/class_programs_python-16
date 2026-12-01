def generator_function():
    yield 10
    yield 20
    yield 30
    yield 40 
    yield 50

for i in generator_function():
    print(i)