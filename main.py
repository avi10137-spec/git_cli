





def get_lists():
   with open("network_traffic.log","r")as net:
       line=net.readlines()
       list1=[]
       for line1 in line:
           line1=line1.split(",")
           list1.append(line1)
       return list1
# print(get_lists())
def get_list_ip_external(func_name):
    func_name()

    list_ip_external=[]
    external=map(lambda list1:list1[1],func_name() )
    external1=[list2 for list2 in external if not list2 .startswith("192.168")and not list2 .startswith("10.") ]
    return external1
def get_port_sensitive(funci):
    funci()
    # porti = map(lambda list1: list1, funci())
    # porti1 = [port for port in porti if port=="22" or port=="23" or port=="3389"]
    porti=filter(lambda item:item[3]=="22" or item[3]=="23" or item[3]=="3389",funci())
    return list(porti)
def get_larrge_bytes(funci):
    funci()
    largi=filter(lambda item:int(item[-1])>5000,funci())
    return list(largi)
def get_mark_size(funci):
    # largi = filter(lambda item: int(item[-1]) > 5000, funci())
    # largi = filter(lambda item: int(item[-1]) <= 5000, funci())
    dicti={str(item):"large" if int(item[-1])>5000 else "normal"for item in get_lists()}
    return dicti
print(get_mark_size(get_lists()))









