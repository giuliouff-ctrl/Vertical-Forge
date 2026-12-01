Ecco la funzione, salvata in `celsius.py`:

```python
def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert a temperature from Celsius to Fahrenheit.

    >>> celsius_to_fahrenheit(0)
    32.0
    >>> celsius_to_fahrenheit(100)
    212.0
    >>> celsius_to_fahrenheit(-40)
    -40.0
    >>> celsius_to_fahrenheit(25)
    77.0
    """
    return celsius * 9 / 5 + 32


if __name__ == "__main__":
    import doctest

    doctest.testmod()
```

Test eseguiti con `python3 -m doctest -v celsius.py`: 4 su 4 passati. Non ho usato nessuna skill del pack Vertical Forge, perché la richiesta non c'entra con il loro scopo.
