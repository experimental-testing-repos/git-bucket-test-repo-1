# Temperature Units

Orbit Weather CLI supports Celsius (`--unit c`), Fahrenheit (`--unit f`), and Kelvin (`--kelvin`).

## Examples

```bash
python3 -m orbit.cli --city "Solaria" --kelvin
```

When `--kelvin` is passed, it takes precedence over `--unit` and formats temperatures with `K`.
