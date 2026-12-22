class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        sz = len(board[0])
        cols = [[""] * len(board) for _ in range(sz)]
        boxes = [[""] * 9 for _ in range(sz)]

        for rownum, row in enumerate(board):
            nums = [n for n in row if n != "."]
            if len(set(nums)) != len(nums):
                return False

            for col, num in enumerate(row):
                cols[col][rownum] = str(num)


        for rownum, row in enumerate(board):
            for colnum, num in enumerate(row):
                boxes[(rownum // 3) * 3 + colnum // 3][(colnum % 3) + 3 * (rownum % 3)] = num

        for col in cols:
            nums = [n for n in col if n != "."]
            if len(set(nums)) != len(nums):
                return False
        
        for box in boxes:
            nums = [n for n in box if n != "."]
            if len(set(nums)) != len(nums):
                return False
        return True




