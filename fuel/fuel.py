def main():
    while True:
        try:
            fraction = input("Fraction: ")
            percent = test_fraction(fraction)
        except ValueError:
            pass
        except ZeroDivisionError:
            pass
        else:
            break

    if percent >= 99:
        print("F")
    elif percent <= 1:
        print("E")
    else:
        print(f"{int(percent)}" + "%")

def test_fraction(fraction):
    nums = fraction.split("/")
    a = int(nums[0])
    b = int(nums[1])
    if a >= 0 and b >= 0 and a <= b:
        percent = float(a/b)
        percent *= 100
        return percent
    else:
        raise ValueError

main()