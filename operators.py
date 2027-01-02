age = 25

has_license = True


#AND - both must be true for (true)
#OR - out of them one must be true for (true)

can_drive = age >= 16 and has_license
print(can_drive)  # True


# OR - at least one must be true
day = "Saturday"
is_weekend = day == "Saturday" or day == "Sunday"
print(is_weekend)  # True

# NOT - reverses the value
is_adult = age >= 18
is_child = not is_adult
print(is_child)  # False


age = 26
has_license = True
drunk = True

can_drive = age>=18 and has_license and drunk


#score shortcuts

score=10
updated_score=15
updated_score*=5
print(updated_score)