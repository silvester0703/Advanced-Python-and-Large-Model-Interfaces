# 迭代器类型  iter

list2 = [11,22,33,44,55]
iter2 = iter(list2)
print(iter2)
# 用 next( 对象 )     对象.__next__()
print( next(iter2))
print( next(iter2))
print( iter2.__next__())
print( iter2.__next__())


# for each in iter2:
#     print(each)
def funcA(x:int):
    data = []
    for i in range(x):
        data.append(i**2)
    return data

result = funcA(5)
print(result)

# 生成 i**2 ，返回出去，但是不结束函数
def funcB(x:int):
    for i in range(x):
        yield i**2

result2 = funcB(5)
print(result2)
print(next(result2))
print(next(result2))
print(next(result2))
print(next(result2))
print(next(result2))


# 0 1 1 2 3 5 8 13 21
def fib():
    a,b = 0,1
    while True:
        yield a
        a,b = b,a+b

fb = fib()
for i in range(22):
    print(next(fb))
