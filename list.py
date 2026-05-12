#sample LIST

# friends = ["Raff","Dixon","John Mark","Jorge","Stella"]
# # lucky_numbers = [1, 2, 3, 4, 5, 6]
#
# print(friends.append("Christine"))
# print(friends.insert(3, "Pinkie"))
# friends.remove("John Mark")
# friends2 = friends.copy()
#
# print(friends[0])
# print(friends[-1])
# print(friends[1:])
# print(friends[2:3])
# print(friends.index("Jorge"))

#IMMUTABLE

value = 6
another_value = value

print("the ID of value:", id(value))
print("the ID of another value:", id(another_value))

print()

value = 8
print("the ID of value:", id(value))

print()

message = "correct"
another_message = message
print("the ID of the message:", id(message))
print("the ID of another message:", id(another_message))

#MUTABLE

