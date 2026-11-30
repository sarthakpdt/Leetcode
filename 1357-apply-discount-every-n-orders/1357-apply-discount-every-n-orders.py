class Cashier(object):

    def __init__(self, n, discount, products, prices):
        """
        :type n: int
        :type discount: int
        :type products: List[int]
        :type prices: List[int]
        """
        self.n=n
        self.discount=discount
        self.count=0
        self.dic={}
        for i in range(len(products)):
            self.dic[products[i]]=prices[i]

    def getBill(self, product, amount):
        """
        :type product: List[int]
        :type amount: List[int]
        :rtype: float
        """
        total=0
        for i in range(len(product)):
            total+=self.dic[product[i]]*amount[i]
        self.count+=1
        if (self.count%self.n==0):
            total=total*(100-self.discount)/100.0
        return float(total)

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)