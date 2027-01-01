# tomi1 c8: first steps after each reset (q0 is the same state at every block start)
import sys; sys.path.insert(0,'.')
from c8_mealy import *
R=load(sys.argv[1],sys.argv[2]); B=blocks_of(R,'S11_reset')
for v in ('v0','v2'):
    print("variant",v)
    for b in B:
        if len(b)>1: print("  block start",b[0]['date'],"first input",inp(b[0],b[1],v),"first output C =",b[1]['C'], "| second input",inp(b[1],b[2],v) if len(b)>2 else None,"output",b[2]['C'] if len(b)>2 else None)
        else: print("  block start",b[0]['date'],"single record, no step")
