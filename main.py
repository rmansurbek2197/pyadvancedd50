class ConsistentHashingCache:
    def __init__(self, nodes):
        self.nodes = nodes
        self.ring = {}
        self.sorted_keys = []

    def add_node(self, node):
        self.nodes.append(node)
        self._rebuild_ring()

    def remove_node(self, node):
        self.nodes.remove(node)
        self._rebuild_ring()

    def _hash(self, key):
        import hashlib
        return int(hashlib.md5(key.encode('utf-8')).hexdigest(), 16)

    def _rebuild_ring(self):
        self.ring = {}
        self.sorted_keys = []
        for node in self.nodes:
            for i in range(100):
                key = f'{node}-{i}'
                hash_key = self._hash(key)
                if hash_key not in self.ring:
                    self.ring[hash_key] = node
                    self.sorted_keys.append(hash_key)
        self.sorted_keys.sort()

    def get_node(self, key):
        if not self.ring:
            return None
        hash_key = self._hash(key)
        for node_key in self.sorted_keys:
            if hash_key <= node_key:
                return self.ring[node_key]
        return self.ring[self.sorted_keys[0]]

class Cache:
    def __init__(self):
        self.cache = {}
        self.nodes = ['node1', 'node2', 'node3']
        self.consistent_hashing = ConsistentHashingCache(self.nodes)

    def add_node(self, node):
        self.consistent_hashing.add_node(node)

    def remove_node(self, node):
        self.consistent_hashing.remove_node(node)

    def get(self, key):
        node = self.consistent_hashing.get_node(key)
        if node not in self.cache:
            self.cache[node] = {}
        return self.cache[node].get(key)

    def set(self, key, value):
        node = self.consistent_hashing.get_node(key)
        if node not in self.cache:
            self.cache[node] = {}
        self.cache[node][key] = value


cache = Cache()
cache.set('key1', 'value1')
print(cache.get('key1')) 
cache.add_node('node4')
cache.remove_node('node2') 
print(cache.get('key1'))