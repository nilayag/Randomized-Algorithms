import subprocess
import csv
import sys
from Crypto.Util import number
from datetime import datetime

sys.set_int_max_str_digits(0)

BIT_LENGTHS = [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 6144, 8192, 10240, 12288, 16384, 20480, 24576, 32768]
TRIALS_PER_LENGTH = 5
EXECUTABLE_PATH = './PrimeChecker' 
CSV_FILENAME = 'composite_benchmark.csv'

def get_fast_odd_composite(bits):
    while True:
        n = number.getRandomNBitInteger(bits)
        if n % 2 != 0 and n % 5 != 0:
            return n

def run_cpp_test(n_str):
    try:
        process = subprocess.Popen([EXECUTABLE_PATH], 
                                   stdin=subprocess.PIPE, 
                                   stdout=subprocess.PIPE, 
                                   stderr=subprocess.DEVNULL, 
                                   text=True)
        stdout, _ = process.communicate(input=n_str)
        for line in stdout.split('\n'):
            if "Time taken" in line:
                return float(line.split(':')[1].split()[0])
    except:
        pass
    return None

with open(CSV_FILENAME, 'w', newline='', buffering=1) as f:
    writer = csv.writer(f)
    writer.writerow(['Bit Length', 'Avg Time (ms)'])
    
    for bits in BIT_LENGTHS:
        times = []
        for _ in range(TRIALS_PER_LENGTH):
            c = get_fast_odd_composite(bits)
            t = run_cpp_test(str(c))
            if t is not None:
                times.append(t)
        
        avg_time = sum(times) / len(times) if times else 0
        writer.writerow([bits, f"{avg_time:.4f}"])
        f.flush()