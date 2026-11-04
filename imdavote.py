age = int(input("Enter your age"))
vote = lambda age:"Eligibl for vote" if age >=18 else "Not eligible for vote"
print(vote(age))
