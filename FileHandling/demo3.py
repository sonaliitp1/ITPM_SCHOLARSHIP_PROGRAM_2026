# with open("f3.txt","w+") as fp:
#     fp.write("MSE is Metrix evaluation techiniques for regression model")
#     fp.write("Confusion Matrix is metrix evaluation for classification based models")
#     fp.seek(0)
#     content = fp.read() 
#     print(content)


with open("f3.txt","r") as fp:
    content = fp.read()
    words = content.split()
    wordcounts = len(words)
    print(wordcounts)


