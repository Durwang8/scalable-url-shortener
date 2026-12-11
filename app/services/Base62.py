CHARACTERS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
def encode_base62(num):
    if num==0:
        return "0"
    ans=[]

    while num>0:
        x=num%62
        ans.append(CHARACTERS[x])
        num=num//62


    ans.reverse()

    return "".join(ans)

def decode62(code):
    num=0

    for c in code:
        num=num*62+CHARACTERS.index(c)

    return num

if __name__ == "__main__":
    print(encode_base62(125))
    print(decode62("21"))
    print(encode_base62(0))       # 0
    print(encode_base62(61))      # Z
    print(encode_base62(62))      # 10
    print(decode62("Z"))     # 61
    print(decode62("10"))    # 62
    print(decode62("1a"))    # 72