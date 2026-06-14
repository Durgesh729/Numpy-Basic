import numpy as np
arr=np.array([[1,2,3,4,5],
              [6,7,8,9,10],
              [11,12,13,14,15],
              [16,17,18,19,20],
              [21,22,23,24,25],
              [26,27,28,29,30]])
def firtrow():
    return arr[0]
def Lastrow():
    return arr[-1]
def thirdcolumn():
    return arr[:,2]
def firstthreerow():
    return arr[:3]
def lastthreerow():
    return arr[-3:]
def firsttwocolumn():
    return arr[:,:2]
def lasttwocolumn():
    return arr[:,-2:]
def rows1to3column2to4():
    return arr[1:4,2:5]
def rowsfrom2():
    return arr[2:]
def columnfrom3():
    return arr[:,3:]
def stepby2row(): 
    return arr[::2] # take row by step 2
def stepby2column():
    return arr[:,::2]
def bottomright3x2():
    return arr[-3:,-2:]
def topleft4x3():
    return arr[:4,:3]
def reverseordrows():
    return arr[::-1]
def reverseordcolumns():
    return arr[:,::-1]
def reverseboth():
    return arr[::-1,::-1]
def middleblock2x3():
    return arr[2:4,1:4]
def firstandlastrow():
    return arr[0,-1]
def firstandlastcolumns():
    return arr[:,[0,-1]]
def alloddrow():
    return arr[1::2]
def allevencolumns():
    return arr[:,::2]
def row4column2():
    return arr[4,2]
def valuecontaining18row():
    return arr[3]
def valuecontaining14column():
    return arr[:,3]
def cornervalues():
    return arr[[0,0,-1,-1],[0,-1,0,-1]]
def centralcolumn():
    return arr[:,len(arr[0])//2]
def rows1to4bystep2():
    return arr[1:5,::2]
def everyrowcolumn1to3():
    return arr[:,1:4]
def centerblock():
    return arr[len(arr)//2-1 : len(arr)//2+1,len(arr[0])//2-1 : len(arr[0])//2+1]

print(arr)
with open("Questions.txt","r",encoding="utf-8") as file:
    f=file.readlines()
for line in f:
    print(line.replace("\t", " "), end="")
func = [
    firtrow, Lastrow, thirdcolumn, firstthreerow,
    lastthreerow, firsttwocolumn, lasttwocolumn,
    rows1to3column2to4, rowsfrom2, columnfrom3,
    stepby2row, stepby2column, bottomright3x2,
    topleft4x3, reverseordrows, reverseordcolumns,
    reverseboth, middleblock2x3, firstandlastrow,
    firstandlastcolumns, alloddrow, allevencolumns,
    row4column2, valuecontaining18row,
    valuecontaining14column, cornervalues,
    centralcolumn, rows1to4bystep2,
    everyrowcolumn1to3, centerblock
]
while True:
    choice=int(input("Enter number of operation which you want to perform: "))
    if 1<=choice<=len(func):
        print("\n",f[choice-1],func[choice-1](),"\n")
    else:
        print("Give a number in range 1-30")

