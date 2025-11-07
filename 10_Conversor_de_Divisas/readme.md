# Conversor de Divisas

Conversor de monedas entre Pesos Argentinos (ARS), Dólares (USD) y Euros (EUR).

## Características
- 6 tipos de conversión disponibles:
  - ARS ↔ USD
  - ARS ↔ EUR
  - USD ↔ EUR
- Tasas de cambio configurables
- Resultados redondeados a 2 decimales
- Validación completa de entradas
- Manejo de errores con try/except
- Menú interactivo

## Conversiones disponibles
1. **ARS → USD** - Pesos argentinos a dólares
2. **ARS → EUR** - Pesos argentinos a euros
3. **USD → EUR** - Dólares a euros
4. **USD → ARS** - Dólares a pesos argentinos
5. **EUR → USD** - Euros a dólares
6. **EUR → ARS** - Euros a pesos argentinos

## Tasas de cambio
```python
1 USD = 1400 ARS
1 EUR = 1500 ARS
```
*Nota: Las tasas son fijas en el código y pueden modificarse fácilmente.*

## Cómo usar
```
python conversor_de_divisas.py
```

Selecciona el tipo de conversión, ingresa el monto y obtén el resultado instantáneamente.

## Conceptos aplicados
- Variables globales para tasas de cambio
- Match/case para opciones de conversión
- Operaciones matemáticas con divisas
- Validación de opciones con `range()`
- Manejo de excepciones (ValueError)
- Función `round()` para precisión decimal
- Validación separada para opción vs monto
- Salida temprana con break