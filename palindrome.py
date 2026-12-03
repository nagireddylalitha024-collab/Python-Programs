sentence="MCA students learn python"
words=sentence.split()
print(words)
csv_line = '"Anu", 21 ,"MCA"'
fields = csv_line.split(",")
print(fields)
back=" ".join(words)
print(back)
