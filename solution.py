def longest_valid_parentheses(s: str) -> int:
    """Return the length of the longest well-formed parentheses substring."""
    unmatched = [-1]
    longest = 0

    for index, character in enumerate(s):
        if character == "(":
            unmatched.append(index)
        else:
            unmatched.pop()
            if not unmatched:
                unmatched.append(index)
            else:
                longest = max(longest, index - unmatched[-1])

    return longest
