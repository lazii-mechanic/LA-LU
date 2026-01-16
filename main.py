from LU import LU
import random as rd

def genm(vol : int) -> list[list[float]]:
    row = []
    matrix = []
    
    for _ in range(vol):
        for _ in range(vol):
            row.append(rd.randint(1, 10)) # 1_000_000
        
        matrix.append(row)
        row = []
    
    return matrix

m1 = LU([
    [4, 34, 24, 5435, 32],
    [423, 545, 234, 235, 54],
    [5345, 42432, 53245, 234, 234],
    [234, 867, 46, 84, 435],
    [466, 45654, 34, 654, 765]
])


m1.display()

print("|", "-" * 50, "|", "\n\n", sep="")

m2 = LU(genm(3))
m2.display()


