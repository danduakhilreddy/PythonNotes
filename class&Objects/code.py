class Vehicle:
    def __init__(self,mileage,cost):
        self.mileage=mileage
        self.cost=cost
    def getMileage(self):
        return self.mileage
    def getCost(self):
        return self.cost
    def isCarWorth(self):
        if self.cost<500000 and self.mileage>20:
            return True
        else:
            return False


if __name__=="__main__":
    v1=Vehicle(21,450000)
    print(v1.isCarWorth())
    print(v1.getCost())