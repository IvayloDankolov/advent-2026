# Day 3

So I made a day maker. I'm so meta even this acronym...

But enough nonsense, let's check out today's problem.

Looks like we've finally added another dimension and maps are on the menu. And it's good that the elves are finally attempting to undo some of their environmental disasters with more tree planting.

## Part a

Now, that's a fun one. Should be inherently limited at quadratic as even reading the grid once is `O(w*h)`. So we're not even going to talk about naively scanning all vertex combinations here, that's beneath us.

The first obvious thing my mind jumped to is that you only really need to look every non-grid-aligned pair of vertices. And only on one diagonal is enough. After all those fully define a rectangle and you either have all 4 vertices (and you'd just double count if you went the other direction too) or you don't, which is a simple check that you have the remaining 2 in the exact positions you'd expect. That, unfortunately, is cubic not quadratic.

Then I thought what if you use some sort of masking. and go row by row. After all, if you have two vertices in say, positions 0 and 2 on one row, then any time you see two more in positions 0 and 2 on another row, that's another rectangle you can add.

And that's where I remembered an important detail: we're dealing with squares here, not rectangles! Although that rectangle solution would be pretty and you can get away with O(w^2) memory by keeping a sum instead of bitmask. Neat!

But I'm also questioning the quadratic-ness, as it were, here. That's a hard limit just on input parsing, sure, but the actual maximum squares should scale cubically, not quadratically (just on the first row of a square map you'd have `(n-1) * (n-2) / 2` or something from every possible pair, then fewer each row). 

But is that something we can "math out" or an extra scan dimension that's not avoidable? Instinct says not avoidable as you need the information from multiple future rows to see where your pairs line up.

The only question is whether anything actually beats a straightforward scan here. And no I don't mean straightforward scan but SIMD or optimising visit order for cache misses, I absolutely refuse to even think about any of that for AoC.

Yeah I'm just going to stop going on tangents and implement the O(n^3) walk it at this point.

And that's a begrudging star. 


## Part b

Egad, they're multiplying. Those poor visualisations don't really work when you're not using a square font. I was sort of hoping the twist would be do rectangle instead so I could do the neat masking thing while still keeping it cubic.

But no, we just have to go and add a quartic dimension. I mean, other than now also having more possible strides (along both x and y) to check, it doesn't really change the approach from part a where we just have to anchor to the top-left vertex rather than naively checking all combinations. We're still guaranteed a top vertex here.

And with some dissatisfaction, we get the second star. It didn't help that it took 10 tries to get the xstride/ystride limits so they wouldn't be subtly off by one. That wall of shame shall remain uncommitted.