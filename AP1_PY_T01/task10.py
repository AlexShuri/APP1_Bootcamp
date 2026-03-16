import sys

def filPrice(group, time):
    min_price=sys.maxsize
    for year, device in group.items():
        if len(device) < 2:
            continue
        for i in range(len(device)):
            for j in range(i+1, len(device)):
                price_one=device[i]["price"]
                work_time_one=device[i]["work_time"]
                price_two=device[j]["price"]
                work_time_two=device[j]["work_time"]
                if price_one+price_two<min_price and work_time_one+work_time_two==time:
                    min_price=price_one+price_two
    return min_price

def output(sum_min_price):
    if sum_min_price==0:
        print("Устройстав не найдены")
    elif sum_min_price>0:
        print(sum_min_price)
    elif sum_min_price<0:
        print("Error")

def main():
    try:
        N, time=map(int, input().split())
        N, time=int(N), int(time)
        if N>=2 and time>=0:
            group={}
            for i in range(N):
                year, price, work_time=map(int, input().split())
                device={
                    "year":year,
                    "price":price,
                    "work_time":work_time
                }
                if year not in group:
                    group[year]=[]
                group[year].append(device)
            sum_min_price=filPrice(group, time)
            output(sum_min_price)
        else:
            print("N/a")
    except ValueError:
        print("Error")

main()