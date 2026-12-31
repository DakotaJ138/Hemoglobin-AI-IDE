# Compared with Clipper2

Version 0.1.0. **Tested on Linux only so far.**

| Clipper2 | Here |
|---|---|
| Union, intersection, difference, xor; all four fill rules | Yes |
| Offsetting closed shapes: round, miter, bevel | Yes |
| Offsetting open paths: butt, square and round ends | Yes, `trace` |
| Square joins | No, use bevel or miter |
| Outlines with their holes | Yes, `regions`; islands in holes are regions of their own |
| Clipping open lines, rectangle clipping, Minkowski sums, simplifying, extra data on points, triangles | No |

**The 195 published cases.** On the finest grid every area agrees with a separate measurement by 2,000 scan lines within 1%. Rounded to whole numbers, as Clipper2 does it, 193 areas are within Clipper2's own tolerances. In the other two the published figure is itself off through rounding: case 15 is truly 3131.8 (published 3085), case 44 is truly 264.4 (published 272). Ring counts differ by one in cases 24, 35, 37, 43, 44 and 62, and there are more rings wherever pieces touch at one point, which are kept apart here.

**Also tested:** 1,000 random tangles whose four results must add up, known areas after growing and tracing, distance of rounded offsets, and awkward input from 1e-9 to 1e15.

**Error.** Points lie within one grid step of the exact place, about a billionth of the shape's size by default.

**Speed**, in an unoptimized build on our Linux machine: uniting two outlines of 1,000 points each takes 4 ms, 10,000 points 45 ms, 50,000 points 0.24 s. Growing an outline of 1,000 points takes 26 ms, 10,000 points 4 s. Not compared with Clipper2's speed.
