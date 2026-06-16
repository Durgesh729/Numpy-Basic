import numpy as np
matrix = np.array([[1,2,3],
                   [4,5,6],
                   [7,8,9]])
def f1(n1):
    return matrix + n1
def f2(c,n2):
    if c==1:
        return matrix + n2
    elif c==2:
        return matrix - n2
    elif c==3:
        return matrix * n2
    elif c==4:
        return matrix / n2
    elif c==5:
        return matrix**n2
    else:
        return "Give choice in between 1-5 range"

def f3(values, rows, cols):
    if "-" in values:
        start, end = map(int, values.split("-"))
        arr = np.arange(start, end + 1)
    else:
        arr = np.array(list(map(int, values.split())))
    required = rows * cols

    if len(arr) != required:
        print("\n Incorrect Information")
        print(f"Matrix size ({rows},{cols}) needs {required} values")
        print(f"But you entered {len(arr)} values")
        print("Fill information mathematically correct")
        return

    matrix2 = arr.reshape(rows, cols)

    print("\nMatrix 1:")
    print(matrix)

    print("\nMatrix 2:")
    print(matrix2)

    try:
        print("\nAddition Result:")
        print(matrix + matrix2)

    except ValueError:
        print("\n Operation Not Possible")
        print("Matrix shapes are mathematically incompatible")
        print(f"Matrix1 Shape : {matrix.shape}")
        print(f"Matrix2 Shape : {matrix2.shape}")


print(matrix,"\n")
print("1.Automatic Shape Expansion. \n2.Operation between array and scalar \n3.Operation between different shaped.")
while True:    
    choice=int(input("Enter number of choice operation you want to perform: "))
    n=choice
    if n==1:
        print(f1(list(map(int,input("Enter number of list: ").split()))))
    elif n==2:
        print(f"What Operation you want to perform : \n1.Addition.\n2.Subtraction\n3.Multiplication\n4.Division\n5Power\n")
        print(f2(int(input("Enter number of choice: ")),int(input("\nEnter number to perform operation on that: "))))
    elif n==3:
        values=input("Enter values or range: ")
        rows=int(input("Enter size (row): "))
        cols=int(input("Enter size (cloumn): "))
        f3(values, rows, cols)
    else:
        print("\nEnter choice in between 1-3")
