def multiply(x,y) :
    end = len(x)
    tuple = ()
    for i in range(0,end) :
        m = x[i] * y[i]
        tuple += (m,)
    return tuple
x = (3,4,9)
y = (4,5,6)
print("The result of multiplication is",multiply(x,y))