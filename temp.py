


# class Depends:
#     def __init__(self,funk):
#         self.funk=funk

# class Annotated:
#     def __init__(self,asy,dep):
#         self.asy=asy
#         self.dep=dep

# def test_1():
#     return "ok"

# dep=Depends(test_1)
# asy=Annotated("AsyncSession")

# print(dep.funk())
der=range(100000)
print(der)

def wer():
    for i in range(1,1000+1):
        if i%200==0:
           yield i



for i in wer():
    if i%1000==0:
        print(i)