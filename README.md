# FMR

**F**ilter, **M**ap, **R**educe , a from-scratch implementation of the
classic functional programming trio, built to understand how higher-order
functions actually work under the hood.

## Why

Instead of just using Python's built-in `filter()`, `map()`, and
`functools.reduce()` as black boxes, I rebuilt them myself to understand:
- How functions can be passed around as arguments (higher-order functions)
- How an accumulator pattern works in `reduce`

## Functions

### `filterX(Task, Elements)`
Returns only the elements for which `Task(element)` is `True`.
```python
filterX(checkeven, [1, 2, 3, 4])
# [2, 4]
```

### `mapX(Task, Elements)`
Applies `Task` to every element and returns the transformed list.
```python
mapX(increment, [1, 2, 3])
# [2, 3, 4]
```

### `reduceX(Task, Elements)`
Combines all elements into a single value using an accumulator.
```python
reduceX(add, [1, 2, 3, 4])
# 10
```

## Known limitation

`reduceX` hardcodes the accumulator's starting value at `0`. That's correct
for sum-style reductions, but would give wrong results for something like
multiplication (which needs a starting value of `1`). Left as-is for now
since this was built for the addition use case , a natural next step would
be to accept an optional starting value.

## Possible extensions

- Accept an optional initial value in `reduceX`
- `forEachX` — side-effect-only iteration
- `findX` — return the first matching element

## License

MIT — see [LICENSE](LICENSE).
