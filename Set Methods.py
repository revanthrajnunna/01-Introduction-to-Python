setA = {"Reva" , "Raj", "Nunna"}
setB = {"Revanth", "RevanthRaj", "RevanthRajNunna", "Reva"}

# Union Set

union_set = setA.union(setB)
print(union_set)

# Update Set

update_union_set = setA.update(setB)
print(setA, setB)

# Intersection Set

intersection_set = setA.intersection(setB)
print(intersection_set)

# Intersection Update

intersection_update = setA.intersection_update(setB)
print(setA, setB)

# Symmetric Difference (A union B) - (A intersection B)

symmetric_difference = setA.symmetric_difference(setB)
print(symmetric_difference)

# Difference (A - B)

difference = setA.difference(setB)
print(difference)

# Difference update 

difference_update = setA.difference_update(setB)
print(difference_update)

# isdisjoint (Check if the items are present in other set)
# Returns true if same items are not present in both the set 
# Returns false if same items are present in both the set

isdisjoint = setA.isdisjoint(setB)
print(isdisjoint)

# issuperset (Checks if all the items of a particular set are present in a the original set)
# Returns true if present in the original set
# Returns flase if not present in the original set

issuperset = setA.issuperset(setB)
print(issuperset)

#issubset (Checks if all the items of the original set are present in a particular set)
# Returns true if present
# Returns flase if not present

issubset = setA.issubset(setB)
print(issubset)

# add (If you want to add a single item to the set)

setA.add("Hi")
print(setA)

# update (It is also be used if you want to add multiple items in a set)

setA.update("Hi", "Hiii", "Hiiiii")
print(setA)

# remove/discard (It can be used to remove or discard the items from the list)
# If you want to delete item using remove and if it is not present in the set then it 
# throws an error, if used discard then it does not throw an error

setA.remove("Hi")
print(setA)

# pop (Removes the last item of the set but we do not know which item is being popped 
# because sets are unordered)

setA.pop()
print(setA)

# del (It is a keyword which is used for deleting the entire set)

del setA

# clear (This does not delete the set but it only clears all items in the set)

setB.clear()
print(setB)

# check if item exists

if "Reva" in setB:
    print("Present")
else:
    print("Not Present")
    