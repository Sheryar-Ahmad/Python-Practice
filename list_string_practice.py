def reverse_words(sentence):
    words = sentence.split()
    words.reverse()
    return " ".join(words)

def count_characters(text):
    counts = {}
    for char in text:
        if char != " ": 
            counts[char] = counts.get(char, 0) + 1
    return counts

def remove_duplicates(nums):
    seen = set()
    result = []
    for num in nums:
        if num not in seen:
            result.append(num)
            seen.add(num)
    return result

def find_common_elements(list1, list2):
    return list(set(list1).intersection(set(list2)))

def is_anagram(word1, word2):
    if len(word1) != len(word2): 
        return False
    return sorted(word1.lower()) == sorted(word2.lower())

def running_sum(nums):
    result = []
    current_total = 0
    for num in nums:
        current_total += num
        result.append(current_total)
    return result

# main stuff
if __name__ == "__main__":
    print("reverse:", reverse_words("hello world from python"))
    
    print("char count:", count_characters("hello"))
    
    print("remove dupes:", remove_duplicates([1, 2, 2, 3, 4, 4, 5]))
    
    print("common:", find_common_elements([1, 2, 3, 4], [3, 4, 5, 6]))
    
    print("anagram:", is_anagram("Listen", "Silent"))
    
    print("running sum:", running_sum([1, 2, 3, 4]))
