import numpy as np

class MatrixCalculator2x3:
    def __init__(self):
        self.rows = 2
        self.cols = 3
    
    def input_matrix(self, name="Matrix"):
        """Input a 2x3 matrix from user"""
        print(f"\nEnter elements for {name} (2x3):")
        matrix = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                while True:
                    try:
                        value = float(input(f"Element [{i+1}][{j+1}]: "))
                        row.append(value)
                        break
                    except ValueError:
                        print("Please enter a valid number!")
            matrix.append(row)
        return np.array(matrix)
    
    def display_matrix(self, matrix, name="Matrix"):
        """Display matrix in formatted way"""
        print(f"\n{name}:")
        for row in matrix:
            print(" ".join(f"{val:8.2f}" for val in row))
    
    def add_matrices(self, mat1, mat2):
        """Add two 2x3 matrices"""
        if mat1.shape != mat2.shape:
            raise ValueError("Matrices must have the same dimensions!")
        return mat1 + mat2
    
    def subtract_matrices(self, mat1, mat2):
        """Subtract two 2x3 matrices"""
        if mat1.shape != mat2.shape:
            raise ValueError("Matrices must have the same dimensions!")
        return mat1 - mat2
    
    def scalar_multiply(self, matrix, scalar):
        """Multiply matrix by a scalar"""
        return matrix * scalar
    
    def multiply_matrices(self, mat1, mat2):
        """Multiply two matrices (2x3 * 3x2 = 2x2)"""
        if mat1.shape[1] != mat2.shape[0]:
            raise ValueError("Number of columns in first matrix must equal number of rows in second matrix!")
        return np.dot(mat1, mat2)
    
    def transpose(self, matrix):
        """Transpose matrix (2x3 -> 3x2)"""
        return matrix.T
    
    def menu(self):
        """Display menu options"""
        print("\n=== MATRIX CALCULATOR (2x3) ===")
        print("1. Add two matrices")
        print("2. Subtract two matrices")
        print("3. Multiply by scalar")
        print("4. Multiply two matrices (2x3 * 3x2)")
        print("5. Transpose matrix")
        print("6. Exit")
    
    def run(self):
        """Main calculator loop"""
        while True:
            self.menu()
            choice = input("\nEnter your choice (1-6): ")
            
            try:
                if choice == '1':
                    print("\n=== MATRIX ADDITION ===")
                    mat1 = self.input_matrix("Matrix A")
                    mat2 = self.input_matrix("Matrix B")
                    result = self.add_matrices(mat1, mat2)
                    self.display_matrix(mat1, "Matrix A")
                    self.display_matrix(mat2, "Matrix B")
                    self.display_matrix(result, "Result (A + B)")
                
                elif choice == '2':
                    print("\n=== MATRIX SUBTRACTION ===")
                    mat1 = self.input_matrix("Matrix A")
                    mat2 = self.input_matrix("Matrix B")
                    result = self.subtract_matrices(mat1, mat2)
                    self.display_matrix(mat1, "Matrix A")
                    self.display_matrix(mat2, "Matrix B")
                    self.display_matrix(result, "Result (A - B)")
                
                elif choice == '3':
                    print("\n=== SCALAR MULTIPLICATION ===")
                    matrix = self.input_matrix("Matrix")
                    scalar = float(input("Enter scalar value: "))
                    result = self.scalar_multiply(matrix, scalar)
                    self.display_matrix(matrix, "Original Matrix")
                    self.display_matrix(result, f"Result (Matrix * {scalar})")
                
                elif choice == '4':
                    print("\n=== MATRIX MULTIPLICATION ===")
                    print("Note: First matrix is 2x3, second matrix must be 3x2")
                    mat1 = self.input_matrix("Matrix A (2x3)")
                    print("\nNow enter 3x2 matrix for multiplication:")
                    mat2 = []
                    for i in range(3):
                        row = []
                        for j in range(2):
                            value = float(input(f"Element [{i+1}][{j+1}]: "))
                            row.append(value)
                        mat2.append(row)
                    mat2 = np.array(mat2)
                    result = self.multiply_matrices(mat1, mat2)
                    self.display_matrix(mat1, "Matrix A (2x3)")
                    self.display_matrix(mat2, "Matrix B (3x2)")
                    self.display_matrix(result, "Result (A * B)")
                
                elif choice == '5':
                    print("\n=== MATRIX TRANSPOSE ===")
                    matrix = self.input_matrix("Matrix")
                    result = self.transpose(matrix)
                    self.display_matrix(matrix, "Original Matrix (2x3)")
                    self.display_matrix(result, "Transposed Matrix (3x2)")
                
                elif choice == '6':
                    print("Thank you for using the Matrix Calculator!")
                    break
                
                else:
                    print("Invalid choice! Please enter 1-6.")
                    
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An error occurred: {e}")

if __name__ == "__main__":
    calculator = MatrixCalculator2x3()
    calculator.run()
