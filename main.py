import dis

def oqib_tushun():
    # O'qib chiqadigan funksiya
    def funksiya():
        a = 5
        b = 10
        c = a + b
        return c

    # Funksiya uchun bytecode o'qib chiqadi
    dis.dis(funksiya)

oqib_tushun()
```

```python
import dis

def oqib_tushun():
    # O'qib chiqadigan funksiya
    def funksiya():
        a = 5
        b = 10
        c = a + b
        return c

    # Funksiya uchun bytecode o'qib chiqadi
    dis.dis(funksiya)

oqib_tushun()
