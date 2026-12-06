class Solution(object):
    def isValidSudoku(self, board):
        """
        :type board: List[List[str]]
        :rtype: bool
        """
        for i in range(9):
            row=[]
            for j in range(9):#row ni check cheysthunanu duplicates kosam ela oka kotha array loki tiskoni vati oka size batti row ki column ki difference i j loop placement matramam A 
                if board[i][j]!=".":
                    row.append(board[i][j])
            if len(row)!=len(set(row)):
                return False
        for j in range(9):
            col=[]
            for i in range(9):
                if board[i][j]!=".":
                    col.append(board[i][j])
            if len(col)!=len(set(col)):
                return False
        for r in range(0,9,3):
            for c in range(0,9,3): #eedi enduku antey only 3 rows checking kosam A step up check like oka oka grid kosam inner loop loo oka grid matram chusthamu eekada em owthunadi antey row and column 3 steps jump owthunnadi why coz oka grid size 3 kabbati
                box=[]
                for i in range(r,r+3):
                    for j in range(c,c+3):
                        if board[i][j]!=".":
                            box.append(board[i][j])
                if len(box)!=len(set(box)):
                    return False
        return True
                         
                