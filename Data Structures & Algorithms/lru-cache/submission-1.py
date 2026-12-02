class LRUCache:
    class LRUNode:
        def __init__(self, key, val, prev, next):
            self.value = val
            self.key = key
            self.prev = prev
            self.next = next

    #Helper functions for LRU Cache
    def append_node(self, node):
        self.lru_tail.prev.next = node
        node.prev = self.lru_tail.prev
        node.next = self.lru_tail
        self.lru_tail.prev = node
        return node

    def remove_node(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def __init__(self, capacity: int):
        self.max_cap = capacity
        self.count = 0
        self.cache = dict()
        self.lru_head = self.LRUNode(None, None, None, None)
        self.lru_tail = self.LRUNode(None, None, self.lru_head, None)

        self.lru_head.next = self.lru_tail

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        else:
            #Set/update lru
            node = self.cache[key]
            self.remove_node(node)
            self.append_node(node)

            return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].value = value
            self.remove_node(self.cache[key])
            self.append_node(self.cache[key])
        else:
            self.count += 1
            if(self.count > self.max_cap):
                lru_key = (self.lru_head.next).key
                self.cache.pop(lru_key, None)
                self.remove_node(self.lru_head.next)
                self.count -= 1
            self.cache[key] = self.append_node(self.LRUNode(key, value, None, None))

