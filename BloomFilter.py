import math 
from BitHash import BitHash
from BitVector import BitVector

  

class BloomFilter(object):
    """
    A Bloom Filter is a space-efficient probabilistic data structure used to test
    whether an element is a member of a set. False positives are possible, but
    false negatives are not. Uses multiple hash functions to set bits in a bit array.
    """     
    

    def __bitsNeeded(self, numKeys, numHashes, maxFalsePositive):
        """
        Calculates the minimum number of bits needed in the bit vector to achieve
        the desired false positive rate.
        """        
        # Calculate the proportion of bits expected to stay 0 
        p = 1 - maxFalsePositive ** (1/numHashes) 
        
        # Calculate the minimum number of bits needed to hit target false positive rate  
        N = math.ceil(numHashes / (1 - p ** (1/numKeys))) 
        return N 
    
    
    def __init__(self, numKeys, numHashes, maxFalsePositive):
        """
        Initializes the Bloom Filter by computing the required bit vector size
        and setting up internal state.
        """        
        self.__numKeys = numKeys
        self.__numHashes = numHashes
        self.__maxFalsePositive = maxFalsePositive  
        self.__numBitsSet = 0  
        
        #Calculate how many bits are needed 
        self.__N = self.__bitsNeeded(numKeys, numHashes, maxFalsePositive) 
        
        #Create a bit array 
        self.__bv = BitVector(size = self.__N) 
    
    
    def insert(self, key):
        """   
        Inserts a key into the Bloom Filter by hashing it numHashes times and
        setting the corresponding bit positions to 1.
        
        Only increments the bit count when a bit transitions from 0 to 1,
        avoiding double-counting bits already set by a previous key.
        """        
        d = self.__numHashes
        for i in range(1, d+1):  
            # Hash the key and map it to a valid bit position 
            position = BitHash(key, i) % self.__N 
            
            #Only update if the bit transitions from 0 to 1 
            if self.__bv[position] == 0: 
                self.__bv[position] = 1
                self.__numBitsSet += 1

    def find(self, key):
        """  
        Checks whether a key is possibly in the Bloom Filter.
        Hashes the key numHashes times and checks each corresponding bit.
        If any bit is 0, the key was definitely never inserted (no false negatives).
        If all bits are 1, the key was probably inserted (false positives are possible). 
        Return True if found, False if not found 
        """        
        d = self.__numHashes
        for i in range(1, d+1): 
            position = BitHash(key, i) % self.__N 
            if self.__bv[position] != 1: #If any bit is 0, the key was not inserted 
                return False 
            
        return True #If all bits were 1, key was inserted 
       
    
    def falsePositiveRate(self):
        """
        Estimates the current false positive rate based on how many bits are set.
        Uses the formula:
                phi = (bits set to 0) / N          
                P   = (1 - phi) ^ numHashes        
        """        
        #Calculate proportion of bits set to 0        
        zeros = self.__N - self.__numBitsSet 
        phi = zeros / self.__N  
        
        #Calculate the probability that all numHashes bits happen to be set for a random key 
        P = (1-phi)**self.__numHashes 
        return P 
        
    
    def numBitsSet(self):
        """
        Returns the total number of bits currently set to 1 in the bit vector.
        """        
        return self.__numBitsSet 

def __main():
    """
    Demonstrates the Bloom Filter using a word list.
    
    1. Inserts the first numKeys words from wordlist.txt into the filter
    2. Verifies no inserted words are missing (checks for false negatives)
    3. Tests the next numKeys words (unseen words) to measure false positive rate
    """    
    numKeys = 100000
    numHashes = 4
    maxFalse = .05
    
    # Create the Bloom Filter
    bf = BloomFilter(numKeys, numHashes, maxFalse) 
    
    #Insert the first numKeys words into the filter
    a = open("wordlist.txt")
    count = 0
    line = a.readline()
    while line and count < numKeys:
        word = line.strip()
        bf.insert(word)
        count += 1 
        line = a.readline()  
    a.close() 
    
    # Report the theoretical false positive rate based on current bit density
    print("Theoretical false positive rate: " + str(bf.falsePositiveRate()))

    # Verify all inserted words are found (no false negatives)
    a = open("wordlist.txt")
    count = 0
    missing = 0 
    line = a.readline()
    while line and count < numKeys:
        word = line.strip()
        found = bf.find(word)
        if not found: missing += 1 
        count += 1 
        line = a.readline()    
    
    print("Words missing from bloom filter: " + str(missing)) 
    
    #Test the next numKeys words that have not been inserted to see how many false positives there are 
    count = 0
    words = 0 
    line = a.readline()
    while line and count < numKeys:
        word = line.strip()
        found = bf.find(word)
        if found: words += 1 
        count += 1 
        line = a.readline() 
    
    print("Words falsely found in the bloom filter: " + str(words)) 

    #calculate the percentage of false positives 
    percentage = words / numKeys * 100
    print("Percentage of false positives: " + str(percentage)) 
    
    a.close()

    
if __name__ == '__main__':
    __main()       

