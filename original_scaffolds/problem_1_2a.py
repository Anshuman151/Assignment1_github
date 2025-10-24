import random
import numpy as np
import argparse # See https://docs.python.org/3/library/argparse.html
### TODO: BEGIN: import libraries below if needed

### TODO: END: import libraries above if needed

def multiply_row(args):
    row, B = args
    return [sum(a * b for a, b in zip(row, col)) for col in zip(*B)]

def generate_matrix(n):
    mat = [[int(random.random()*10) for _ in range(n)] for _ in range(n)]
    l1_norm = np.linalg.norm(mat, 1)
    sum_dig_entries = np.trace(mat)
    eigvals = np.linalg.eigvals(mat)
    print(f"L1 norm of the generated matrix: {l1_norm}")
    print(f"Sum of diagonal entries of the generated matrix: {sum_dig_entries}")
    print(f"Eigen values of the generated matrix: {eigvals[:5]}")
    return mat

def compute_multiplication(A, B):
    return [multiply_row((row, B)) for row in A]

def calculate_parallelizable_percentage(serial_time, parallelizable_time):
    ### TODO: BEGIN: Add/Change code below

    parallelizable_percentage = 0

    ### TODO: END: Add/Change code above

    return parallelizable_percentage

def main(n): 
    random.seed(1)
    
    ### TODO: BEGIN: Add/change code below
    
    n = args.n
    print(f"Generating two {n}x{n} matrices...")
    A = generate_matrix(n)
    B = generate_matrix(n)
    print(f"Calculating C = A x B matrix...")
    C = compute_multiplication(A, B)

    parallelizable_percentage = calculate_parallelizable_percentage(0, 0)

    print(f"Parallelizable portion: {parallelizable_percentage:.2f} %")

    ### TODO: END: Add/change code above

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Multiply two matrices.')
    parser.add_argument(
        '-n', 
        '--n',
        type=int,
        default=1000,
        help='Number of rows and columns of the matrices'
    )

    args = parser.parse_args()
    
    main(args.n)

    ### TODO: BEGIN: Add/change code below for testing

    ### TODO: END: Add/change code above for testing
    