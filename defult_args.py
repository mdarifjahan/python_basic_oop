# def sum(num1,num2,num3):
#     result=num1+num2+num3
#     return result
# total=sum(10,20,30)
# print(total)

# def sum(num1,num2,num3=0): # akane num3=0 optional raka hoyece jdi peramitter na dei tarpro run krbe
#     result=num1+num2+num3 # jdi kono funcation ar vitor veriable k optionar rakte hy tahle 0 dara tar man assign krte hy
#     return result
# total=sum(20,40)
# print(total)

# args
# def sum(*number):
#     print(number)
#     for num in number:
#         print(num,end=", ")
# sum(10,30,30,40,50,60)

def sum(num1, num2,*number):
    print(number)
    for num in number:
        print(num,end=", ")
sum(10,30,30,40,50,60)