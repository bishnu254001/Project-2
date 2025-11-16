import pandas as pd
di ={"name":["akash","alok","ajeet","swapnil","saurabh"],
     "roll_no":[1,2,3,4,5],
     "branch":["etce","etce","aiml","ds","cse"]
s1 = pd.DataFrame(di,[1,2,3])
s1.to_csv("mydata.csv")
     print(s1)
     
