import queue

# create a visited_websites
visited_websites = queue.LifoQueue()

# some previously visited websites
visited_websites.put('instagram.com')
visited_websites.put('uek.krakow.pl')
visited_websites.put('microsoft.com')

website = None #moje

while True:
   obecna = website #moje
   website = input('Enter website name (0 for back): ')

   if website == '0':
      if visited_websites.empty():
         break
      else:
         print('<-- Going back to a previously visited website')
         website = visited_websites.get()
   #elif website != "":
   #   ...
   else:
      if obecna != None:
         visited_websites.put(obecna)

   # print name of website you are currently viewing
   print('You are currently viewing:', website)
   print()
