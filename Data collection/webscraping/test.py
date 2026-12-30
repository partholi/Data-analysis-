

with open(r'A:\All python files\webscraping\credential.txt' , 'r' , encoding="utf-8") as file:
   credentials = file.read().split("\n")
haleluyayesu = 1
print(f" {haleluyayesu}  this is the text in the file")
print("hello")
print(credentials)


user_email = credentials[0].split(':' )[1]
user_pass = credentials[1].split(':')[1]

print(f"\n\n\n {user_email} \n {user_pass}")