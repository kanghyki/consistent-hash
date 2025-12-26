from consistent_hash import ConsistentHashRing

ring = ConsistentHashRing(replicas=100, seed=0)

ring.add_node("server-A")
ring.add_node("server-B")
ring.add_node("server-C")

print(ring.get_node("user:1"))
print(ring.get_node("user:2"))

before = {k: ring.get_node(k) for k in ["k1", "k2", "k3", "k4", "k5"]}

ring.add_node("server-D")

after = {k: ring.get_node(k) for k in ["k1", "k2", "k3", "k4", "k5"]}

for k in before:
    print(k, before[k], "to", after[k])
