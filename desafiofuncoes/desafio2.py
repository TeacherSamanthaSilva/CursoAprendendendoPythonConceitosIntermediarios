import functools

def mult(a, b):
    return a * b

def multiplicar_por(n):
    return functools.partial(mult, b=n)

def multiplicar_por(n):
    return functools.partial(lambda a, b: a * b, b=n)

def multiplicar_por(n):
    def f(x):
        return x * n
    return f
