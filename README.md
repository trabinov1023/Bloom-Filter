# Bloom Filter

A Python implementation of a Bloom Filter — a space-efficient probabilistic data structure used to test whether an element is a member of a set. False positives are possible, but false negatives are not.

## How It Works

The filter uses multiple hash functions to map keys to positions in a bit array. When inserting a key, each hash function sets a bit at its corresponding position. When checking for a key, if any bit is 0, the key was definitely never inserted. If all bits are 1, the key was probably inserted.

Both insertion and lookup run in **O(1)** time, as the number of hash functions is fixed regardless of how many keys are stored.

## Files

- `BloomFilter.py` — Core implementation
- `wordlist.txt` — Word list used for testing
- `BitHash.py` — Hash function utility
- `BitVector.py` — Bit array utility

## Usage

```python
bf = BloomFilter(numKeys=100000, numHashes=4, maxFalsePositive=0.05)
bf.insert("hello")
bf.find("hello")   # True
bf.find("xyz")     # False (or rare false positive)
```

## Parameters

| Parameter | Description |
|---|---|
| `numKeys` | Expected number of keys to insert |
| `numHashes` | Number of hash functions to use |
| `maxFalsePositive` | Target maximum false positive rate (e.g. 0.05 = 5%) |

## Dependencies
- `BitHash`
- `BitVector`

## Credits
- `wordlist.txt` — [Princeton CS Real-World Data Sets](https://introcs.cs.princeton.edu/java/data/)
- `BitHash.py` — Professor Alan J. Broder
- `BitVector.py` — Avinash Kak
