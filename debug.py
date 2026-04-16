
# SCENARIO: Clean up a list of database IDs by removing all
# odd numbers (invalid IDs) from the collection.

#  ORIGINAL BUGGY VERSION

def clean_database_buggy(record_ids):
    # Requirement: Remove all odd numbers from the list
    for record_id in record_ids:
        if record_id % 2 != 0:
            record_ids.remove(record_id)
    return record_ids

# Test (buggy)
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database_buggy(data)
print(f"Buggy Result:    {cleaned}")
# EXPECTED: [4, 6, 10]
# ACTUAL:   [3, 4, 6, 9, 10]  <-- Bug! 3 and 9 are skipped


# TASK 2 - EXPLANATION (as comments)

# --- 1. THE OBSERVATION ---
# The logic first skips a number at index 1.
# When record_id=1 (index 0) is removed, the value 3 shifts
# from index 1 to index 0. But the for-loop advances to index 1,
# which now holds 4. So 3 is never checked and never removed.
# The same skip happens with 9 when 7 is removed.

# --- 2. THE "WHY" ---
# When you remove an item from a list while iterating forward,
# all items after the removed one shift left by one index.
# The loop pointer has already moved to the next index, so it
# now points to the item that shifted into the removed item's old
# position — effectively skipping it entirely. The pointer is
# "blind" to the next element because the list shrank under it.

# --- 3. THE FIX — TWO APPROACHES ---

# FIX 1: Iterate in REVERSE (modifies the original list)
# Iterating backwards means removals only affect indices
# higher than (or equal to) the current position, so items
# not yet visited are never shifted.

def clean_database_reverse(record_ids):
    for record_id in reversed(record_ids):
        if record_id % 2 != 0:
            record_ids.remove(record_id)
    return record_ids

data1 = [1, 3, 4, 6, 7, 9, 10]
print(f"Fix 1 (Reverse): {clean_database_reverse(data1)}")
# OUTPUT: [4, 6, 10] 


# FIX 2: Build a NEW list (immutable / safe approach)
# Never touch the original list. Use a list comprehension
# to collect only even numbers into a brand-new list.

def clean_database_new_list(record_ids):
    return [record_id for record_id in record_ids if record_id % 2 == 0]

data2 = [1, 3, 4, 6, 7, 9, 10]
print(f"Fix 2 (New list): {clean_database_new_list(data2)}")
# OUTPUT: [4, 6, 10] 