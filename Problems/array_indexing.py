s = ""
t = "hello"



def isSubsequence(s: str, t: str):
    if not s:
        return True
    
    i =0
    for c in t:
        print("c", c)
        if c == s[i]:
            
            i+=1
            print("i", i)
            if i == len(s):
                return True
    return False

# def isSubsequence(s: str, t: str):
#     check_list =[]
#     mapped = {}
#     l = len(s)

#     # Create a loop to check t with the entire string s
#     # for n,i in enumerate(t):
#     #     print(t[n:l+n])
#     #     if t[n:l+n] == s:
#     #             print("True from this check")
#     #             return True
    

#     for n,i in enumerate(s):
#         flag =0
        
#         for m,j in enumerate(t):
#             if i == j and m not in mapped:
#                 check_list.append(m)
#                 mapped[m] = i
#                 flag = 1
        
#             # if flag == 0:
#             #     return False
            
#             # if t[m:l+m] == s:
#             #     print("True from this check")
#             #     return True
    
#     check = check_list.copy()
#     check.sort()
#     print(check, check_list)
#     if check == check_list:
#         return True
#     else:
#         return False

print(isSubsequence(s,t))