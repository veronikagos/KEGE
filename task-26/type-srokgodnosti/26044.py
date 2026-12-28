with open(r'../task-files/2622.txt') as file:
    n = int(file.readline())
    products = [i.strip().split() for i in file]

nums = []
for product in products:
    num = min(product, key= lambda x: int(x))
    nums.append(num)
nums = sorted(nums, key= lambda x: int(x))

start = []
end = []
last_num = nums[-1]
for num in nums:
    for product in products:
        if num == product[0]:
            start.append(product)
        elif num == product[1]:
            end = [product] + end
        elif last_num == product[0] or last_num == product[1]:
            last_num = product

ans_1 = products.index(last_num) + 1

reiting = start + end
for pos, val in enumerate(reiting, start=1):
    print(pos, val)
# 522 ['97582', '97257']
ans_2 = 966 - 522
print(ans_1, ans_2)
