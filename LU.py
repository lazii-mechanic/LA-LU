class LU:
    def __init__(self, mtx : list[list[float]]):
        self.matrix : list[list[float]] = mtx


    def check(self, Umatrix : list[list[float]]) -> bool:
        for i in Umatrix:
            if (len(Umatrix) != len(i)):
                return False
        return True
        
 
    def inital(self, lenth : int) -> list[list[float]]:
        pivot = 0
        row = []
        Lmatrix = []
        
        for _ in range(lenth):
            for _ in range(lenth):
                row.append(0)
            
            row[pivot] = 1
            pivot += 1
            Lmatrix.append(row)
            row = []
        
        return Lmatrix
        

    def getL(self, cof : float, i : int, k : int, pivot : int, Lmatrix : list[list[float]]) -> list[list[float]]:
        Lmatrix[i+k][pivot] = cof
        
        return Lmatrix


    def getLU(self, arr : list[list[float]]) -> list[list[list[float]]]:
        Umatrix = arr.copy()
        if (not self.check(Umatrix)):
            return"Matrix is not quadratik!"
        
        Lmatrix = self.inital(len(Umatrix)) # *
        
        pivot : int = 0 
        count : int = len(Umatrix) # 3
        
        for k in range(len(Umatrix) - 1): # k:0
            for i in range(1, count): # 1
                cof : float = Umatrix[i+k][pivot] / Umatrix[pivot][pivot] # k:0, i:1, pivot:0 cof:4
                Lmatrix = self.getL(cof, i, k, pivot, Lmatrix) # *
                for j in range(len(Umatrix)): # 2 1
                    Umatrix[i+k][j] = Umatrix[i+k][j] - (cof * Umatrix[pivot][j]) # k:0, i:1, pivot:0, count:2, len:3
                    
            pivot += 1 # 1
            count -= 1 # 2
        return [Umatrix, Lmatrix]


    def display(self) -> None:
        ans1 = self.getLU(self.matrix)
        for j in ans1:
            for i in range(len(j)):
                print(*j[i])
            print("\n\n")


if __name__ == "__main__":
    
    m1 = LU([
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ])
    
    m1.display()

    print("|", "-" * 50, "|", "\n\n", sep="")
    
    m2 = LU([
        [1.0, -2.0, -2.0, -3.0],
        [3, -9, 0, -9],
        [-1, 2, 4, 7],
        [-3, -6, 26, 2]
    ])
    
    m2.display()
