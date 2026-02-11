





def get_lists():
   with open("network_traffic.log","r")as net:
       line=net.readlines()
       list1=[]
       for line1 in line:
           line1=line1.split()
           list1.append(line1)
       return list1

