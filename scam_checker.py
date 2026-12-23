print("\n=== welcome to scam detector ===")

suspicious_words =["login","verify","free gift","claim","password"] #used list concept here

url = input("\nplease enter the suspecious mail you got: ").lower()

if url.startswith("https://"):
    print("\nHTTPS connection detected")
elif url.startswith("http://"):
    print("\nHTTP connection detected-this connection is not encrypted")
else:
    print("\nUnsupported or invalid URL format\n")
    exit()

found = [] #empty list

for word in suspicious_words:
    if word in url:
        found.append(word)
if found:
    print("\nWarning: suspicious word deteccted in the url")
    print("The detected key words are : ",found)
else :
    print("\nNo suspicious words detected")
    print("This url may be safe")
print("\n==Thank you==\n") 