from multiprocessing import Pool

def fib(n):
    if n <= 2:
        return 1
    return fib(n-1) + fib(n-2)

if __name__ == "__main__":
    with Pool(4) as p:
        results = p.map(fib, [30, 31, 32, 33])
        print(results)