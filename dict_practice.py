def count_votes(votes):
    results = {}
    for name in votes:
        if name in results:
            results[name] += 1
        else:
            results[name] = 1
    return results

def get_winner(vote_counts):
    winner = ""
    highest_votes = 0
    for name, count in vote_counts.items():
        if count > highest_votes:
            highest_votes = count
            winner = name
    return winner

def invert_dictionary(original_dict):
    inverted = {}
    for key, value in original_dict.items():
        inverted[value] = key
    return inverted

def filter_pass_students(students):
    passed = {}
    for name, score in students.items():
        if score >= 50:
            passed[name] = score
    return passed

def get_longest_word(words_list):
    longest = ""
    for word in words_list:
        if len(word) > len(longest):
            longest = word
    return longest

# main stuff
if __name__ == "__main__":
    votes = ["Ali", "Sara", "Ali", "John", "Ali", "Sara"]
    
    vote_counts = count_votes(votes)
    print("Votes:", vote_counts)
    print("Winner:", get_winner(vote_counts))
    
    my_dict = {"a": 1, "b": 2, "c": 3}
    print("Inverted:", invert_dictionary(my_dict))
    
    students = {"Ali": 85, "Sara": 45, "John": 72, "Mia": 30}
    print("Passed:", filter_pass_students(students))
    
    words = ["apple", "banana", "kiwi", "strawberry", "fig"]
    print("Longest:", get_longest_word(words))
