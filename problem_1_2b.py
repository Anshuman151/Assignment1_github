import random
import numpy as np
import argparse # See https://docs.python.org/3/library/argparse.html
### TODO: BEGIN: import libraries below if needed
import time
from multiprocessing.pool import Pool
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

def compute_multiplication(A, B, num_workers):
    ### TODO: BEGIN: Implement multiprocessing below

    chunk_size = max(1, len(A) // (num_workers * 4))

    with Pool(processes=num_workers) as pool:

        multiplied_matrix = pool.map(multiply_row, [(row, B) for row in A], chunksize=chunk_size)

    return multiplied_matrix

    ### TODO: END: Implement multiprocessing above

def main(n, num_workers): 
    random.seed(1)
    
    ### TODO: BEGIN: Add/change code below if needed
    with Pool(processes=2) as pool:
        A, B = pool.map(generate_matrix, [n, n])
    # A = generate_matrix(n)
    # B = generate_matrix(n)
    print(f"Calculating C = A x B matrix...")
    time_start = time.time()
    C = compute_multiplication(A, B, num_workers)
    time_end = time.time()
    print(time_end-time_start)

    ### TODO: END: Add/change code above if needed

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Multiply two matrices in parallel.')
    parser.add_argument('-n', '--n', type=int, default=1000, help='Matrix size (rows/cols)')
    parser.add_argument('-w', '--workers', type=int, default=2,
                        help='Number of worker processes (default: use 2 cores)')
    args = parser.parse_args()

    main(args.n, args.workers)

    ### TODO: BEGIN: Add/change code below for testing

    ### TODO: END: Add/change code above for testing