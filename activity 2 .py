s1={2,3,1}
s2={'a','b','c'}

s3=list(zip(s1,s2))
print(s3,"/n")

list1=[10,20,30,40,50]
list2=[100,200,300,400,500]
for x,y in zip(list1,list2[::-1]):
    print(x,y)

stocks=['reliamce','infoysys','tcs']
prices=[2175,3305,7863]

new_dict={stocks:prices for stocks,
          prices in zip(stocks,prices)}
print('/n{}'.format(new_dict))