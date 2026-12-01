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
    >>> round(celsius_to_fahrenheit(36.6), 2)
    97.88
    """
    return celsius * 9 / 5 + 32


if __name__ == "__main__":
    import doctest

    doctest.testmod()
```

Il doctest copre punto di congelamento, ebollizione, il punto in cui le due scale coincidono (-40) e un valore decimale. Esegui i test con `python3 -m doctest -v celsius.py`: 4 test passati.
