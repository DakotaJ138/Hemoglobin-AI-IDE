import ctypes,sys
for p in sys.argv[1:]:
    l=ctypes.CDLL(p); l.tick.restype=ctypes.c_double; l.tick.argtypes=[ctypes.c_double]*2
    print(p, l.tick(0.1,2.0))
