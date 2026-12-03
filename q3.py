dividend = int(input("Enter dividend: "))
divisor = int(input("Enter divisor: "))

remainder = dividend - (dividend // divisor) * divisor
print("Remainder:", remainder)