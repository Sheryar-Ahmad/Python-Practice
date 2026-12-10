def clean_text(text):
    cleaned = text.lower()
    cleaned = cleaned.replace(".", "")
    cleaned = cleaned.replace(",", "")
    cleaned = cleaned.replace("!", "")
    return cleaned

def count_words(text):
    cleaned = clean_text(text)
    words = cleaned.split()
    return len(words)

def capitalize_words(text):
    words = text.split()
    capitalized = []
    for word in words:
        capitalized.append(word.capitalize())
    return " ".join(capitalized)

def format_receipt(items, prices):
    if len(items) != len(prices):
        return "Error: Items and prices do not match."
        
    print("\nITEM            |    PRICE")
    
    total = 0
    for i in range(len(items)):
        name = items[i]
        price = prices[i]
        total += price
        print(f"{name:<15} | ${price:>7.2f}")
        
    print(f"\nTOTAL           | ${total:>7.2f}\n")


if __name__ == "__main__":
    sample_text = "Hello World! This is a simple, text-processing test."
    
    print("Original:", sample_text)
    print("Cleaned:", clean_text(sample_text))
    print("Word Count:", count_words(sample_text))
    print("Capitalized:", capitalize_words(sample_text))
    
    shopping_items = ["Apple", "Bread", "Milk"]
    shopping_prices = [0.99, 2.50, 3.25]
    format_receipt(shopping_items, shopping_prices)
