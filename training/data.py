def outer(func):
    def wrapper(*args,**kwargs):
        print("Hello")
        func(*args,**kwargs)
    return wrapper
def even_odd(n):
    for num in range(1,n):
        if num%2==0:
            print(num)
        else:
            print(odd)