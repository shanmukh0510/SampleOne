import csv
#Reading csv

with open(r"C:\Users\shanm\Downloads\hr_analytics_intermediate_dataset.csv","r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)


#Writing csv

with open("employees.csv","a",newline="") as file:
    writer= csv.writer(file)
    #writer.writerow(["ID","Name","Age","Salary"])
    writer.writerow(["2","ravi","19","190000"])
    writer.writerow(["3","raj","29","190000"])