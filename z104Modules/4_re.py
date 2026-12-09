import re 

# text = 'this is my mail kirankr@gmail.com'

# pattern = r"\w+@\w+\.\w+"

# result = re.search(pattern,text)

# print(result.group())


# import re
# text  = 'hhii i am kiran 3232 and how are 433 you 4323'

# rex = '\d+'
# result = re.findall(rex, text)
# print(result)

text  = 'fdshdfdfs67 fds7sdfsjkn 98fdcv 7fd 7fsda sdg 5434'
rex = '\w'
p = re.compile('\w+')
result = re.findall(rex,text) 
print(p.findall( 'fdshdfdfs67 fds7sdfsjkn 98fdcv 7fd 7fsda sdg 5434'))
print(p.findall( 'fdshdf#dfs67 fds7s#$fd 7fsda s&g 5434'))
print(result)