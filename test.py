# # name = input("What is your name: ")
# # age = int(input("How old are you: "))
# # height = float(input("How tall are you: "))
# # name = name + " yusuf"
# # age = age + 1
# # print(f"My name is {name}.\nI am {age} years old.\nI am {height} cm tall.")
# x = "awesome"

# def myfunc():
#     print("python is " + x)
    
# steps = ["Learn", "Build", "Share"]

# # Write a for loop below.
# i = 0

# while i < 2 :
#     i += 1
# #     print(steps[i])

# def get_words(paragraph):
#     paragraph = paragraph.replace(",", "")
#     paragraph = paragraph.replace(".", "")
#     paragraph = paragraph.replace("!", "")

#     words = paragraph.split()

#     counts = {}

#     for word in words:
#         counts[word] = counts.get(word, 0) + 1

#     sorted_words = sorted(counts, key=counts.get, reverse= True)
#     return sorted_words[:3]
    
# print (get_words("hello hello world world"))



def count_up(n):
    if n < 1:
        return []
    
    numbers = []
    for i in range(1, n+1):
        numbers.append(i)
    return numbers
print(count_up(5))
  
    
