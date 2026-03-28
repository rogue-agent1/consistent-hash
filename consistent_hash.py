#!/usr/bin/env python3
"""consistent_hash - Consistent hashing ring."""
import sys,hashlib,bisect
class HashRing:
    def __init__(s,nodes=None,replicas=150):
        s.replicas=replicas;s.ring={};s.keys=[];s.nodes=set()
        for n in(nodes or[]):s.add(n)
    def _hash(s,k):return int(hashlib.md5(k.encode()).hexdigest(),16)
    def add(s,node):
        s.nodes.add(node)
        for i in range(s.replicas):h=s._hash(f"{node}:{i}");s.ring[h]=node;bisect.insort(s.keys,h)
    def remove(s,node):
        s.nodes.discard(node)
        for i in range(s.replicas):h=s._hash(f"{node}:{i}");s.ring.pop(h,None);s.keys.remove(h)
    def get(s,key):
        if not s.keys:return None
        h=s._hash(key);i=bisect.bisect(s.keys,h)%len(s.keys);return s.ring[s.keys[i]]
    def distribution(s,n=10000):
        from collections import Counter;c=Counter(s.get(str(i)) for i in range(n))
        return{k:v/n for k,v in sorted(c.items())}
if __name__=="__main__":
    nodes=sys.argv[1:] or["node1","node2","node3"]
    r=HashRing(nodes);print(f"Ring: {len(r.keys)} virtual nodes for {len(nodes)} nodes")
    for key in["user:1","user:2","user:3","session:abc","order:42"]:print(f"  {key} → {r.get(key)}")
    print("Distribution:");
    for n,p in r.distribution().items():print(f"  {n}: {p:.1%}")
