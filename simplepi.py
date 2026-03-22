import argparse
from mpmath import *
import tqdm
parser = argparse.ArgumentParser()
parser.add_argument("--terms", type=int, default=5,
                     help="Number of Chudnovsky series terms")
parser.add_argument("--digits", type=int, default=5, 
                       help="Number of digits of pi") 
parser.add_argument("--save", action="store_true", default=True, 
                        help="Save to a file"
)      
parser.add_argument("--no-save", action="store_false", dest="save", default=False,
                       help="Do not save to a file")
parser.add_argument("--version", action="store_true", default=False,
                       help="Print version")         
                  
args = parser.parse_args()
terms = args.terms
digits = args.digits
save = args.save
version = args.version
if version:
  print("Simplepi v1.0")
  exit()
cache = {}
def factorial(x):
  if x in cache:
   return cache[x]
  else:
   cache[x] = fac(x)
   return cache[x]
def pi(digits, terms):
    mp.dps = digits - 1
    total = mp.mpf(0)
    for k in tqdm.tqdm(range(terms), desc="Computing pi", colour="green"):
       n1 = (-1)**k
       n2 = factorial(6*k)
       n3 = (545140134*k + 13591409)
       numerator = n1 * n2 * n3
       d1 = fac(3*k)
       d2 = fac(k)**3
       d3 = mp.mpf(640320)**(3*k + mp.mpf(3/2))
       denominator = d1 * d2 * d3
       total += mp.mpf(numerator) / mp.mpf(denominator)
    print("Done!")
    if save:
     open(f"pi_{digits}.txt", "w").write(str(1/(12*total)))
     print(f"Saved to pi_{digits}.txt")
    else:
     print(str(1/(12*total)))
pi(digits, terms)