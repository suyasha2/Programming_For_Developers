def segment_marketing_query(user_query, marketing_keywords_dictionary):
    # Set allows for O(1) average-time complexity lookups
    word_set = set(marketing_keywords_dictionary)
    # Memoization dictionary to store results of previously seen substrings
    memo = {}

    def backtrack(remaining):

        if remaining in memo:
            return memo[remaining]
        
        # Base Case: Successfully reached the end of the string
        if not remaining:
            return [""]
        
        current_results = []
        
        # Try every possible prefix of the remaining string
        for i in range(1, len(remaining) + 1):
            prefix = remaining[:i]
            
            # If prefix is in the dictionary, find segments for the rest
            if prefix in word_set:
                suffix_segments = backtrack(remaining[i:])
                for segment in suffix_segments:
                    # Combine prefix with the results from the rest of the string
                    combined = (prefix + " " + segment).strip()
                    current_results.append(combined)
        
        # Store result in memo before returning
        memo[remaining] = current_results
        return current_results

    return backtrack(user_query)


# Example 1: Matches your Screenshot

ex1_query = "nepaltrekkingguide" 
ex1_dict = ["nepal", "trekking", "guide", "nepaltrekking"]

# Example 2: Complex Keyword Combinations
ex2_query = "visitkathmandunepal"
ex2_dict = ["visit", "kathmandu", "nepal", "visitkathmandu", "kathmandunepal"]

# Example 3: No Valid Segmentation
ex3_query = "everesthikingtrail"
ex3_dict = ["everest", "hiking", "trek"]

print(f"Example 1 Output: {segment_marketing_query(ex1_query, ex1_dict)}")
print(f"Example 2 Output: {segment_marketing_query(ex2_query, ex2_dict)}")
print(f"Example 3 Output: {segment_marketing_query(ex3_query, ex3_dict)}")