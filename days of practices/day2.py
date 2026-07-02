#Remove Duplicate from sorted Array

def remove_duplicates(arr):
    seen = set()      
    result = []       

    for x in arr:     
        if x not in seen:
            seen.add(x)
            result.append(x)

    return result
arr = [1, 2, 3, 2, 4, 1, 5, 6, 3, 7]
print("Original List:", arr)
print("List after removing duplicates:", remove_duplicates(arr))

#Best time to Buy and sell Stock

def maxProfit(prices):
    min_price = float('inf')  
    max_profit = 0             

    for price in prices:
        if price < min_price:
            min_price = price
        else:
            profit = price - min_price
            if profit > max_profit:
                max_profit = profit

    return max_profit
prices = [7, 1, 5, 3, 6, 4]

print("Stock Prices:", prices)
print("Maximum Profit:", maxProfit(prices))

#Group Anagram

def groupAnagrams(strs):
    groups = {}

    for word in strs:
        key = "".join(sorted(word))

        if key not in groups:
            groups[key] = []

        groups[key].append(word)

    return list(groups.values())
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
print("Input:", words)
print("Grouped Anagrams:", groupAnagrams(words))