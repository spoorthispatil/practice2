import sys
def leap_year(year):
    return year%400==0 or (year%100!=0 and year%4==0)
if __name__=="__main__":
    if len(sys.argv)==2:
        script_name=sys.argv[0]
        year=int(sys.argv[1])
    else:
        year=2024
    print(f"{year} is a leap year: {leap_year(year)}")
