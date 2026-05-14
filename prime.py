import subprocess
import csv
from Crypto.Util import number
from datetime import datetime

BIT_LENGTHS = [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 6144, 8192, 10240]
TRIALS_PER_LENGTH = 3
EXECUTABLE_PATH = './PrimeChecker' 
CSV_FILENAME = 'prime_benchmark.csv'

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
    writer.writerow(['Bit Length', 'Time (ms)'])
    
    for bits in BIT_LENGTHS:
        times = []
        for _ in range(TRIALS_PER_LENGTH):
            p = number.getPrime(bits)
            t = run_cpp_test(str(p))
            if t is not None:
                times.append(t)
        
        avg_time = sum(times) / len(times) if times else 0
        
        writer.writerow([bits, f"{avg_time:.4f}"])
        f.flush()

print(f"Results saved to {CSV_FILENAME}.")