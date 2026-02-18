def change(s):
    try:
        return float(s)
    except:
        return None
def clean(text):
    return text.strip().lower()
tests = ['123',' 321', 'hello  ', '5734 ', '   world  ']
result = [change(i) for i in tests]
result2 = [clean(y) for y in tests]
print(result)
print(result2)