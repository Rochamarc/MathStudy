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
    def identity(self) -> list[list]:
        """Generates an identity matrix based on the number of rows and columns"""

        self.check_square_matrix()

        return [ [ 1 if c == r else 0 for c in range(self.columns)] for r in range(self.rows) ]

    @property
    def transpose(self):
        """Change rows for columns"""
        
        return [ [ self._matrix[i][z] for i in range(len(self._matrix)) ]  for z in range(len(self._matrix[0])) ]
    
    def __mul__(self, matrix_b):

        self.check_for_multiplication(matrix_b)
        
        mult_matrix = Matrix(self.rows, matrix_b.columns) # new instance
        new_matrix = mult_matrix.matrix.copy() 

        rows_length, b_rows_length, b_columns_length = self.rows, matrix_b.rows, matrix_b.columns

        matrix_b = matrix_b.matrix.copy()

        for x in range(rows_length):
            for y in range(b_columns_length):
                for z in range(b_rows_length):
                    new_matrix[x][y] += self._matrix[x][z] * matrix_b[z][y]
         
        mult_matrix.matrix = new_matrix
        return mult_matrix

    def check_square_matrix(self) -> None:
        """Check if the value of the rows are equal to value of columns"""

        if self.rows != self.columns:
            raise(ValueError, "this is not a square matrix")

    def check_for_multiplication(self, matrix_b) -> None:
        """Check if the number of columns for matrix A are equal to the rows of matrix B"""

        if self.columns != matrix_b.rows:
            raise(ValueError, "Number of columns for matrix A does not match rows from matrix B")

    def check_for_addition(self, matrix_b) -> None:
        """Check if the number of rows and columns from matrix a is the same of matrix b"""

        # exclusive disjunction
        if (self.rows != matrix_b.rows) is not (self.columns != matrix_b.columns):
            raise(ValueError, "the number of rows and columns from matrix A does not match rows and columns from matrix B")


if __name__ == "__main__":
    m = Matrix(2,2)
    n = Matrix(2,2)
    o = Matrix(2,3)
    p = Matrix(3,2)

    m.matrix = [
        [1, 2],
        [3, 4]
    ]

    n.matrix = [
        [0, 1],
        [1, 0]
    ]

    o.matrix = [
        [2, -1, 0],
        [4, -3, 1],
    ]

    p.matrix = [
        [1, 2],
        [3, 6],
        [4, 8]
    ]

    mult = m * n

    print(mult.matrix)

    # Testar comutatividade da soma e multiplicação