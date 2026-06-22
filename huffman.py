#!/usr/bin/env python3
"""Huffman Coding — optimal prefix-free compression."""
import heapq, collections

class Node:
    def __init__(self, char=None, freq=0, left=None, right=None):
        self.char, self.freq, self.left, self.right = char, freq, left, right
    def __lt__(self, other): return self.freq < other.freq

def build_tree(text):
    freq = collections.Counter(text)
    heap = [Node(c, f) for c, f in freq.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        l, r = heapq.heappop(heap), heapq.heappop(heap)
        heapq.heappush(heap, Node(freq=l.freq+r.freq, left=l, right=r))
    return heap[0] if heap else None

def build_codes(node, prefix="", codes=None):
    if codes is None: codes = {}
    if node is None: return codes
    if node.char is not None: codes[node.char] = prefix or "0"
    build_codes(node.left, prefix + "0", codes)
    build_codes(node.right, prefix + "1", codes)
    return codes

def compress(text):
    tree = build_tree(text)
    codes = build_codes(tree)
    encoded = "".join(codes[c] for c in text)
    padding = 8 - len(encoded) % 8
    encoded += "0" * padding
    result = bytearray([padding])
    for i in range(0, len(encoded), 8):
        result.append(int(encoded[i:i+8], 2))
    return bytes(result), codes

def decompress(data, codes):
    padding = data[0]
    bits = "".join(format(b, "08b") for b in data[1:])
    if padding: bits = bits[:-padding]
    rev = {v: k for k, v in codes.items()}
    result, cur = [], ""
    for bit in bits:
        cur += bit
        if cur in rev: result.append(rev[cur]); cur = ""
    return "".join(result)

if __name__ == "__main__":
    text = "the quick brown fox jumps over the lazy dog. " * 100
    comp, codes = compress(text)
    print(f"Huffman: {len(text)} -> {len(comp)} bytes ({len(comp)/len(text)*100:.1f}%)")
    print(f"Verified: {decompress(comp, codes) == text}")\n