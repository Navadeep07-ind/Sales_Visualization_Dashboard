import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("sales.csv")

print("-----SALES VISUALIZATION DASHBOARD-----")

while True:
    
    print("\n1.View Sales Data")
    print("2.Product-Price Bar Chart")
    print("3.Category Pie Chart")
    print("4.Quantity Histogram")
    print("5.Revenue Analysis Chart")
    print("6.Exit\n")
    
    try:
        
        choice=int(input("Enter Choice:"))
        
        if choice==1:
            print("\n",df)
            
        elif choice==2:
            plt.figure(figsize=(10,6))
            plt.bar(df["Product"],df["Price"])
            plt.title("PRODUCT-PRICE BAR CHART")
            plt.xlabel("PRODUCT")
            plt.ylabel("PRICE")
            plt.show()
            
        elif choice==3:
            category_count=df["Category"].value_counts()
            plt.pie(category_count,labels=category_count.index,autopct="%1.1f")
            plt.title("CATEGORY PIE CHART")
            plt.show()
            
        elif choice==4:
            plt.hist(df["Quantity"],bins=6)
            plt.title("QUANTITY DISTRIBUTION")
            plt.xlabel("Quantity")
            plt.ylabel("Frequency")
            plt.show()
            
        elif choice==5:
            df["Revenue"]=df["Quantity"]*df["Price"]
            plt.figure(figsize=(10,6))
            plt.plot(df["Product"],df["Revenue"],color='blue',marker='o',linestyle='--',linewidth='2')
            plt.title("REVENUE ANALYSIS")
            plt.grid()
            plt.xlabel("Product")
            plt.ylabel("Revenue")
            plt.show()
            
        elif choice==6:
            print("Exited!")
            break
        
        else:
            print("Invalid Choice")
            
    except ValueError:
        print("Please enter a Number")
        