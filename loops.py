# list -> is data structure to store multiple values  of any type in a single variable.
# array -> is data structure to store multiple values of same data type in a single variable.

list_of_clouds = ["aws","azure","gcp","digitalocean"] 
list_of_clouds.append("ibmcloud")  # to add a value at the end of the list.
list_of_clouds.insert(2, "oraclecloud")  # to add a value at a specific index in the list.

print ("list of clouds are: ", list_of_clouds)
print (len(list_of_clouds))
print(type(list_of_clouds))

# to iterate through the list and print each cloud name.
for i in list_of_clouds:
    print(">",i)