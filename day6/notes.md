# Day 6

Our train journey continues. Let's see where Sunday takes us to...

Yeah, I'm sure the elves shooed us away because pixie dust was unsafe to handle, 
and not because they were in the middle of an epic acid trip.

Instead, we get to do cable management. Joy!

## Part one

Well, while you could bust out graph theory for day 5 to do it properly, today they really hit us on the head with it,
what with quite literally parsing a (deduplicated) neighbours list.

I mean, if we take the problem statement at face value, and this is guaranteed to be a complete grid with no misplaced connections,
and an odd length (so) then surely it should be somehow possible to do it linear on the number of vertices.

Although if it were we'd have to figure out how to get around the lack of directionality.

But let me not get ahead of myself. Here are the basic observations first:

1. The max possible neighbours are 4 for inner cells, so there should be no asymptotic factor in the solution on the number of edges
2. We can locate some things by number of neighbours only: 2 for the grid corners, 3 for the grid edges.

### Tangent: Ripping it up

So a very simple algorithm, conceptually, that would solve this that has a nice visual metaphor is to
just rip the grid apart layer by layer. I'm sure the elves would appreciate that.

Take the entire outer layer (anything with 2 or 3 neighbours), erase it from the graph. Take the next outermost layer, repeat.
Until you get to the center of the LED popsicle.

And, you know, if we're smart enough this can be done linearly but we don't even need to do 3/4rs of the work. Here's how.

### Cornered

Step 0: Find any corner `c`. Guaranteed `O(V)` we're just looking through each for a neighbour count of 2

Step 1: Repeat this sequence until we get to the middle:
1. Take the two edges of `c` that we have not walked yet (for the initial step there are only two)
2. Find their only shared neighbour.
3. Set that as `c` and mark off the two ways we came to it as visited

How do we know we got to the middle? Well, it's a grid, we know it's odd length, and we already start with one corner, 
so we literally know exactly how many repetitions to do ahead of time: `sqrt(V) // 2`

```
c1 i1  #  #  #
i1 c2 i2  #  #
 # i2 c3  #  #
 #  #  #  #  #
 #  #  #  #  #
```

So our find ends up `O(V^(1/2))` and it's actually the graph parsing holding us back. Neat! Neat and shiny, as that's the first star.

Now for the other shoe to drop, I suppose.

## Part two

Oh... well that's less of a twist and more of asking a completely different question. I suppose the lights were already *tangled* enoguh.

Very on theme, going for light 2026.

This time, I don't think we get away with sublinear. because we need the relative distances between 1,2,3 and 2026 to do triangulation.

Now, we could start at 2026 directly as (0, 0) and label out arbitrarily to avoid having to label the entire graph, but the vertex assignments are random anyway, so it doesn't mean it reduces our worst case (2926 and one of the others coudl be in diagonal corners).

And memory footprint is irrelevant, we can't drop the O(V) on it since it's pinned by our graph representation.

So we keep our corner strat.

### Angling it just right

We have to assume that they won't give us collinear points because that obviously makes it uncomputable.

Now, I could just go look this up since I haven't done any sort of triangulation in a billion years, 
but let's just derive it because why the hell not.

Let s1, s2, s3 be the original points (vectors)
Let b1 = s2-s1 and b2 = s3-s1

Similarly, t1, t2, t3 are the target points and d1, d2 the target basis


Take the matrix (b1, b2) and invert it, and that's how we send the original values back to the unit basis.
Multiply that matric by (d1, d2) and you get something that projects anything from original to target orientation.

We could also do algebra here, obviously, but that's incredibly cringe.

And while I will be using numpy here because that's about the only really standout thing python is good for, 
inverting a 2x2 matrix has an explicit formula `1/detM (d -b; -c a)`. So it's trivial enough to write, I'm just lazy.

Now, if you went projective geometry you could compute the basis translation too inside just the matrix operations,
but you wouldn't be doing yourself any favors, it's just an extra - s1 before, and + t1 after.

Chaching, star two.