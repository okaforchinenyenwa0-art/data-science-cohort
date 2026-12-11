def main():
    cleared_goods= 0
    uncleared_goods= 123
    Goods_left= uncleared_goods - cleared_goods
    Number_of_days= 12
    restocked_goods(cleared_goods, uncleared_goods)
    print(f"We have sold {Goods_left} goods in {Number_of_days} days!\ncongratulations!!")
    



def restocked_goods(cleared_goods, uncleared):
    
    
    while uncleared > cleared_goods:
        
        cleared_goods += 5
        print(f"we have {uncleared} left, {cleared_goods} cleared")
    return cleared_goods

        


    
main()