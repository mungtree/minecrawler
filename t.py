from multiprocessing.dummy import Pool as ThreadPool
import time
def print_val(val):
    print(val)


my_array = []
pool = ThreadPool(8)

results = pool.map(print_val, my_array)