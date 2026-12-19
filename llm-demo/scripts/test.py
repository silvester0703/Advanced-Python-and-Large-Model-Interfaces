#
# enumerate()


list2 = ['aa','bb','cc','dd','ee']
for i in range(len(list2)):
    print(i, list2[i])

# enumerate(xx,start=0) 处理xx的每个索引和值，返回内部每个值如下结构的迭代器
#   [ (索引,值),(索引,值),... ]
print( enumerate(list2) )
print( list(enumerate(list2)) ) # [(0, 'aa'), (1, 'bb'), (2, 'cc'), (3, 'dd'), (4, 'ee')]

for i,v in enumerate(list2,start=1):
    print(i , v )


    