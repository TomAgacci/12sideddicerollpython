import math,os,struct,hashlib
print(int((((struct.unpack("!Q",hashlib.sha256(os.urandom(32)).digest()[:8])[0]/2**64)*math.tau)-math.pi)%12)+1)
