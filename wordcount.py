text="hello world hello python world"
words=text.split()
print(words)
freq={}
for w in words:
    freq[w]=freq.get(w,0)+1
print(freq)