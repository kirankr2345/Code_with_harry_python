
# word  = "kiran"
# try:
#     with open(r"c:/Users/Devajja/OneDrive/Desktop/Full stack/Python_code_hurry/I and O/file.txt", "r") as f:
#         content = f.read().strip()
#         if word in content:
#             print("It is right!")
#         else:
#             print("It's wrong!")
# except FileNotFoundError:
#     print("Error: file.txt not found at expected path. Check path or file existence.")
# except Exception as e:
#     print(f"Error reading file: {e}")




# import random

# def game():
#     print("You are playing this game..")
#     score = random.randint(1, 65)

#     with open(r"c:/Users/Devajja/OneDrive/Desktop/Full stack/Python_code_hurry/I and O/hiscore") as f:
#         hiscore = f.read()
#         if(hiscore!=""):
#             hiscore = int(hiscore)
#         else:
#             hiscore = 0
#     print(f"{hiscore}")

#     if(score>hiscore):
#          with open(r"c:/Users/Devajja/OneDrive/Desktop/Full stack/Python_code_hurry/I and O/hiscore","w") as f:
#              f.write(str(score))
#     return score

# game()


##/replaceing donkey as ####

# word = "donkey"
# with open(r"c:/Users/Devajja/OneDrive/Desktop/Full stack/Python_code_hurry/I and O/donkey.txt") as f:
#     content = f.read()

# new_content = content.replace("donkey", "#####")

# with open(r"c:/Users/Devajja/OneDrive/Desktop/Full stack/Python_code_hurry/I and O/donkey.txt","w") as f:
#     content = f.write(new_content)
  



## creating an table

# def generate_tabele(n):
#     table = ""
#     for i in range(1,11):
#         table += (f"{n} X {i} = {n * i }")

#     with open(f"tables\table_{n}","w")as f:
#         f.write(table)
    

# for i in range(2, 21):
#     generate_tabele(i)


f = open(r"c:/Users/Devajja/OneDrive/Desktop/Full stack/Python_code_hurry/I and O/donkey.txt")
content1 = f.read()
f1 = open(r"c:/Users/Devajja/OneDrive/Desktop/Full stack/Python_code_hurry/I and O/donkey.txt")
content2 = f1.read()
if(content1 == content2):
    print("Its right",content1)
else:
    ("Its wrong",content2)