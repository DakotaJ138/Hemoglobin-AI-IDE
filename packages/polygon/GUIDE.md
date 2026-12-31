# polygon

Combines, cuts, grows and traces flat 2D shapes: parts, floor plans, game terrain, outlines for cutting and printing.

A shape is `Vec<Vec<polygon.Point>>`: a list of rings, the last point of each joining its first. Units are yours. Every result has its outlines counterclockwise (y upwards) and its holes clockwise, and no ring crosses or touches itself, so results can go straight into the next call.

| Function | Gives |
|---|---|
| `combine(how, a, b, rules)` | `.Union`, `.Intersection`, `.Difference` (a without b) or `.Xor`. An empty `b` with `.Union` tidies `a` |
| `grow(shape, by, join, rules)` | The boundary moved outwards, or inwards when `by` is negative: walls, clearances, tool paths |
| `trace(path, closed, width, join, cap, rules)` | The shape a pen of that width leaves: roads, grooves, strokes |
| `area(shape)`, `contains(shape, point)` | For results of the functions above |
| `regions(shape)` | Connected pieces, each an `outline` with its `holes` |

```blood
let plate: Vec<Vec<polygon.Point>> = [corners]
let part = polygon.combine(.Difference, plate, holes, polygon.Rules {})?
let clearance = polygon.grow(part, 0.2, .Round { error: 0.01 }, polygon.Rules {})?
let pieces = polygon.regions(part)
```

- `join`: `.Round { error }` (largest distance from the true arc; 0 for a thousandth of the radius), `.Miter { limit }` (sharp; 2 to 4 is usual), `.Bevel`. `cap`: `.Butt`, `.Square`, `.Round`.
- `Rules { fill, step }`: `fill` says what counts as inside for overlapping rings, `.NonZero` unless told otherwise; `.EvenOdd` makes a ring inside a ring a hole. `step` is the smallest length that matters. Leave it 0 for the finest grid, about a billionth of the size, or set it to drop detail you don't want.
- `Unusable { why }` comes for coordinates that aren't numbers, a step too small for the size, or a miter limit out of range.
- Pieces that touch at a single point come back as separate rings.
- Growing takes much longer than combining. Simplify outlines of many thousand points first.
