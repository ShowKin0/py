print()

class student():
    write="i write"
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def read(self,bb):
        self.write=bb
class book(student):
    def __init__(self, name, age,author):
        super().__init__(name, age,)
        self.author = author
        
a=student("张三",18)
print(a.write)
print(a.name)
a.read("i read")
print(a.write)



print()                       # 继承测试
                        
                        
                        
                        
bb=book("李四",20,"张三")
bb.read(bb.author)
print(bb.write)
print(a.write)


print()                       # 读写测试
with open('test.txt','w') as f:
    f.write('hello world')
    f.write('hello world2\n')
    f.write('hello world3')
with open('test.txt','r') as f:
    print(f.read())
print()
with open('test.txt','a') as f:         #追加
    f.write('hello world4\n')
with open('test.txt','r',encoding='utf-8') as f:
    for line in f:
        print(line,end='\n')
        
print()
print()
# with open('test.txt','r+',encoding='utf-8') as f:    模式是读写模式，从文件开头开始覆盖原有内容，而不是追加
with open('test.txt','a+') as f:                #追加读写模式
                    
    f.write('hello world5\n')
    f.seek(0)#将文件指针移动到文件开头
    print(f.read())
# with open('test.txt','a+') as f:                #追加读写模式
    #   f.seek(0)          不能这样    此时确实指向开头
#     f.write('hello world5\n')   但是因为这句，又指向了结尾，他是追加写入
#     ”“”f.seek(0)“”“  所以应该放这里，又指回开头
#     print(f.read())  这样就能从开头开始读了