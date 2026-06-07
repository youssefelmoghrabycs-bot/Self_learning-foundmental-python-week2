front=-1
rear=-1

size=5
QU=[]

def Enqueue(value):
    global front,rear
    if rear!=size-1:
      if front==-1 and rear==-1:
        rear+=1
        front+=1
    
        QU.append(value)
      else:
              QU.append(value)
              rear+=1


    else:
      print("your list it is full")

def DEqueue():
 global front
 if rear!=-1 and front!=-1 and front<=rear:
    front+=1
    
 else:
     print ("queue is empty")

def peek():
    if rear!=-1 and front!=-1 and front<=rear:
      
        print(QU[front],"hhu")
    else:
      print  ("queue it is empty")


def display():
 if rear!=-1 and front!=-1 and front<=rear:
   
   for i in range(front,rear+1):
        print(QU[i],"in queue")
        i+=1
 else:
     print   ("queue it is empty")



Enqueue(4)#اضافه رقم 4
Enqueue(2)#اضافه رقم 2
Enqueue(3)#اضافه رقم 3
print("****//****")
display()#اظهار العناصر
print("****//****")
DEqueue()#حذف العنصر او اخراج العنصر الاول
print("****//****")
display()# اظهار العناصر 2و3
print("WE deleted The first element",QU[0])