import json,sys,urllib.request
names=json.load(open("names.json"))
for pair in sys.argv[1:]:
    i,u=pair.split('=',1); urllib.request.urlretrieve(u,names[int(i)]+'.png'); print(names[int(i)])
