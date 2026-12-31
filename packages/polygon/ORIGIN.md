# Origin

Does the work of **Clipper2** by Angus Johnson (https://github.com/AngusJohnson/Clipper2, Boost Software License 1.0), as read on 31 December 2026.

- **Taken from it:** the choice of functions, the published test cases in `expected/clipper2-polygons.txt` with their tolerances, and the idea of the rounded offset test.
- **Not taken:** its code. The method here is another one: all pieces are cut on a whole-number grid until they meet only at their ends, counted from left to right, and joined into rings. Growing and tracing unite the shape with a band along each side and a piece at each corner.
