# A Dictionary is a collection of {key:value} pairs
# It is ordered and changeable. NO Duplicates

capitals = {"USA": "Washington D.C.",
            "India": "New Delhi",
            "China": "Beijing",
            "Russia": "Moscow"}

# Methods

# get() = used to get a value from the dictionary using the key. (returns None if it does not exist)
#print(capitals.get("USA"))

# update() = used too add in a new key value pair or update an already existing one
#capitals.update({"Germany": "Berlin"})
#capitals.update({"USA": "Detroit"})

# pop() = used to remove a key value pair
#capitals.pop("China")

#popitem() = removes the latest key value pair in a dectionary
#capitals.popitem()

#clear() = pretty obvious
#capitals.clear()

#print(capitals)

#keys() = used to get all the keys in a dictionary without their values in a list
#keys = capitals.keys()
#for key in keys:
#    print(key)

#values() = used to get all the values in a dictionary without their keys in a list
#values = capitals.values()
#for value in values:
#    print(value)

#items() = returns a dictionary object which resembles a 2d list of tuples
#items = capitals.items()
#print(items)

# this can be useful 
#for key, value in capitals.items():
#    print(f"{key}: {value}")

# using the index operator on a dictionary returns the value for the key passed into the argument.
#usa = capitals["USA"]
#print(usa)