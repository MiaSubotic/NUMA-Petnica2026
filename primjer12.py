import math
import pandas as pd
def stirling(n):
    return math.sqrt(2*math.pi*n)*math.pow(n/math.e, n)

def apsolutna(stvarno, procijenjeno):
    abs_err = abs(stvarno - procijenjeno)
    return abs_err

def relativna(stvarno, procijenjeno):
    if(stvarno != 0):
        rel_err = apsolutna(stvarno, procijenjeno) / abs(stvarno)
        return rel_err
    
podaci = []

for i in range(1,16):
    stvarno = math.factorial(i)
    procijenjeno = stirling(i)
    abs_err = apsolutna(stvarno, procijenjeno)
    rel_err = relativna(stvarno, procijenjeno)
    podaci.append((i, stvarno, procijenjeno, abs_err, rel_err))

df_rezultati = pd.DataFrame(podaci)
print(df_rezultati.to_string(index=False))