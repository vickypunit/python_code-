with open("datas.txt", "r") as f:
    cleaned = [line.rstrip() + "\n" 
               for line in f if line.strip()]
with open("datas.txt", "w") as f:
    f.writelines(cleaned)