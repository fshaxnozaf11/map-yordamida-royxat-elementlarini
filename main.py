def kvadratlash(ro'yxat):
    return [element ** 2 for element in ro'yxat]

ro'yxat = [1, 2, 3, 4, 5]
print(kvadratlash(ro'yxat))
```

```python
def kvadratlash(ro'yxat):
    return list(map(lambda element: element ** 2, ro'yxat))

ro'yxat = [1, 2, 3, 4, 5]
print(kvadratlash(ro'yxat))
