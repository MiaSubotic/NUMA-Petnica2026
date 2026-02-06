def apsolutna(stvarno, procijenjeno):
    abs_err = abs(stvarno - procijenjeno)
    return abs_err

def relativna(stvarno, procijenjeno):
    if(stvarno != 0):
        rel_err = apsolutna(stvarno, procijenjeno) / abs(stvarno)
        return rel_err

x = 258.458
y = 258.46

print(apsolutna(x,y))
print(relativna(x,y))