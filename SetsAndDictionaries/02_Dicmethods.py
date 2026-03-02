#methods for dictionaries 

weather={
    "Summer":"Hot",
    "Winter":"Cold",
}

print(weather.items()) #Return a list of (keys,values)tuple

print(weather.keys()) #Returns a list containing keys 

print(weather.values()) #stored values in keys

weather.update({"Summer":"very Hot"})
print(weather)#update the values 

print(weather.get("Summer"))# Returns the value of an item but if item is not present in the list it returns None and that's the difference between weather.get()and weather[] lets see


print(weather.get("Musawir"))#returns none 
#print(weather["Musawir"])#returns error


print(weather.pop("Winter"))  # This will remove "Winter" and print its value
print(weather)  # Printing the updated dictionary