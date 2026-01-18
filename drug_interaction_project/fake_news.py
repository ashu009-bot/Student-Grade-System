import random

print("---showing words from the list---")

subject = ["Ajay devgun" , "modi" , "mamta benerjee" , "Elon musk"]
action = ["spitting gutka" ,"joined congress" ,"left tesla" ," raided"]
place = ["on beach","bengal","pakistan" ,"jammu and kasmir" ,"converted to muslim"]

while True:
  
  word_1 = random.choice(subject)
  word_2 = random.choice(action)
  word_3 = random.choice(place)

  headline = (f"--------  todays headline----{word_1} is {word_2} in {word_3}------")
  print(headline)
  with open("fake_news.txt" , "a") as file:
      file.write(f"\n--------  todays headline----{word_1} is {word_2} in {word_3}------\n" )
      print("headline is saved into file name as fake_news.txt----")

 
  repeat = input("---tell us  if you want to see another headline of today--- chose between [Yes/No]").lower()
  if repeat != "yes":
       print("thats for today-----good bye--!")
       break


  

 
