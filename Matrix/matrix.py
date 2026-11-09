from pprint import pprint


class Matrix(object):
    def __init__(self, rows: int, columns: int) -> None:
        self.rows = rows
        self.columns = columns 
        self._matrix = [ [ 0 for _ in range(columns)] for _ in range(rows) ]

    @property
    def matrix(self) -> list[list]:
        return self._matrix

    @matrix.setter
    def matrix(self, matrix: list) -> None:
        self._matrix = matrix

    @property
    def identity(self):
        for row in self.__identity():
            print(*row, sep="  ", end="\n")

    def __identity(self) -> list[list]:
        """Generates an identity matrix based on the number of rows and columns"""

        identity_matrix = []

        for r in range(self.rows):
            row = [ 1 if c == r else 0 for c in range(self.columns) ]
            identity_matrix.append(row)

        return identity_matrix

    def __mul__(self, matrix_b):
        if not(matrix_b.columns == self.rows):
            raise ValueError("Number of rows from matrix_a is different from the number of columns from matrix_b")
        
        mult_matrix = Matrix(self.columns, matrix_b.rows)   
        new_matrix = mult_matrix.matrix.copy() # a copy of the identity matrix

        rows_length, b_rows_length, b_columns_length = self.rows, matrix_b.rows, matrix_b.columns

        matrix_b = matrix_b.matrix.copy()

        print(self._matrix)
        print(matrix_b)
        for x in range(rows_length):
            for y in range(b_columns_length):
                for z in range(b_rows_length):
                    new_matrix[x][y] += self._matrix[x][z] * matrix_b[z][y]
         
        mult_matrix.matrix = new_matrix
        return mult_matrix

    @property
    def transpose(self):
        """
        """
        
        return [ [ self._matrix[i][z] for i in range(len(self._matrix)) ]  for z in range(len(self._matrix[0])) ]




if __name__ == "__main__":
    m = Matrix(2,2)
    n = Matrix(2,2)

    m.matrix = [
        [1, 2],
        [3, 4]
    ]

    # print(m.transpose)

    n.matrix = [
        [2, -1],
        [4, -3]
    ]

    # print(m.identity)
    # m.identity

    mult = m * n

    print(mult.matrix)