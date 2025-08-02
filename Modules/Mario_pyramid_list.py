l=[" "," "," "," "," "]
def mario_list():
    #v=len(l)
    for i in range(len(l)):
        # l[v-1]="*"*i
        l.append("*")
        #l.remove(" ")
        l.pop(0)
        print(l)  


# l=[" "," "," "," "," "]
# v=len(l)
# for i in range(len(l)):
#      # l[v-1]="*"*i
#      l.append("*")
#      #l.remove(" ")
#      l.pop(0)
#      print(l)    