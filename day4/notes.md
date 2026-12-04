# Day 4

How does one ship the concept of parabolas? Or are we being cheeky hear with osme common parabolic-shaped Christmas item. If there's an obvious reference here I'm too dense.

Also, again with the indigo slander. Pshaw!

And please for all that is holy, don't give HP any more ideas for printer subscriptions.

## Part one

OK, well this isn't what barcodes are in the slightest, so let's drop the surface reading.

Now, it is quite a fun one, this. Finding the shortest repeating pattern that produces the full string, but with partial information and wildcards.

It's basically an information theory compression question. 

Even with the silly impelmentation it tops out at `O(n^2)` for non-wildcards. Now, naively trying possible wildcards might give you a `k^n` explosion in theory, but I'm not going to claim that as fact here since too many wildcards just lets you solve it in 1 so there might be a self-balancing factor in there. But I'm sure it's possible to construct a very evil case by putting colours only in primer positions or something.

So to figure out how to make this quick, the two angles of attack to optimise are: 
* How to avoid a combinatorial explosion in the wildcards
* Is reasoning about every length substring at all avoidable

The second one is difficult, as complex patterns don't have to decompose. Not just prime length ones, you can't e.g. decompose `abccba` to either a length 2 or length 3 pattern.

If we can speed it up with classical string nonsense like suffix trees, we'd need to figure out if we can at all represent this problem as anything else interesting.

### Aside

Actually, here's an interesting observation before we jump to the wildcards. The generator seed has to produce our entire string. So let's say we take `rgbrgbrgbr` and ask this, what are all the positions that can start with an r?

Well, that's `0, 3, 6, 9`. The biggest gap is 3, so clearly no seed can be less than 3 leters long or it would repeat an r too early. It's not guaranteed that the solution is 3, however, just from running it on one letter, as something like `abac` genuinely cannot reduce. You also need to count the gaps before and after the first/last occurences, as `aaba` cannot be produced by a pattern of less length than 3 (or you would trivially generate a `b` before its first occurrence is due, equivalent logic on the suffix).

So that gives us a minimum in linear time with 1 scan of the string, but can that minimum always be hit?

Let's take a random gen and see: `aadaadacbc`. Your theoretical minimum would be 8 to get to that first c, but no, clearly it's irreducible. It would have to end `caa`. So a good optimisation, but not quite enough.

### Another aside

Actually, am I overthinking this way too hard by jumping to global properties? After all, to generate a full string, we must first generate an of its prefixes, then the rest. That implies we could just be looking at a local property that by induction extends to the whole string. Let's try something:


`aaaabaaaabaaacaaab`

Let's walk the shortest pattern character by character

`a, a, a, a, aaaab, aaaab, aaaab, aaaab, aaabaaac, same until end`

After all, two things hold: 
* this is dumber than regular expressions, you can't just do `(aaab)+c`
* The above does not get solved by any pattern more complicated, if `a` suddenly doesn't hold, neither will any repetition of it like `aa`

So all we have to do is keep the shortest pattern around so far (and a marker for how far it's wrapped around) and completely throw it away when it breaks.

In the no wildcard case, you can just walk with 2 pointers of state. and you get a perfectly linear solution

### But what about wildcards

Naturally, this gets deviously complicated. Let me walk through a case to get my bearings:

```scratchpad
o??v???y

o
o
o
ov
ov
ov
ov
o.yv.

If we add
o??v?? ?yr     => oyrv..
o??v? ??y?r    => o.yvr
o??v?? ?y??r   => oy.v.r 
o??v? ??y?? ?r => oryv.

```

It becomes a lot more interesting. Sure, as you hit a wildcard it never changes your pattern, but when you do hit an actual letter, unlike the simple case you don't necessarily have to unwind all the way. You can "Slot in" that letter in an earlier position that would hit only wildcards.

The good part is it can never reduce the pattern size. But as to whether it stays the same or increases, and by how much, well... that is far from trivial. It's pretty much the equivalent of asking what's the lowest modulo ring that numbers `{p1,...,pn}` all have different remainders. Trivially encodable with an arbitrary alphabet and it would firmly put as at `theta(n^2)`. 

But, our alphabet is only 6 letters! So how can we exploit that, because that only allows you so much freedom to construct worst cases. After all, if you have `a` in positions 3 and 5, you don't care at all if they overlap in a pattern. But again, this alphabet is finite, so at a worst case you just generate two subsets proportional to `n` and they still can't overlap with each other at any remainder in a ring.

Well, dang it.

For the second day in a row we've been foiled.

### Stage 5: acceptance

OK, fine, but let's make sure we implement this in a way that's not accidentally cubic. The simplest thing would be to eliminate possible lengths between pairs.

There's probably a cleaner way to do this, but we dodged an O(n^(5/2)) there by caching all divisors up to the max length string.

And we get the shiny star.


## Part two

OK, this is just the same thing but now if you did it cubic you're about to blow up. More of a speed check today than an algorithmic twist.

But I do realise two things. The less important one is that those linear solve notes on the non-wildcard case are bullshit. It's still linear, but you'd need something like a KMP error table, since a break in the current shortest pattern doesn't necessarily mean a worst case disaster. I was overfixating on introducing new letters.

More importantly, though, the square worst case only really holds true on arbitrary big numbers (and not even N^2 since arithmetic also costs time). Since our memory is finite, and thus the pointer size and possible string length, and our positions are upper bound to that, that might be exploitable to compute all possible unique difference multiples quicker.

I guess we aren't quite done going through the stages of grief yet. 

I don't actually think I have the theory off the top of my head to do this, so we'll be doing a short research break.

### Getting convoluted

So some soul searching later (euphemism for looking up articles on the internet about modulo rings), and of course it's FFT.

And the reason is what we're really doing here is asking a question about convolutions. Let's say we're comparing the sets of: `{a1, ..., an} vs {b1, ..., bn}`. If they were encoded as polynomials, then `(x^a1 + ... + x^an) * (x ^ (-b1) ... + x^ (-bn))` is precisely the encoding of the differences. That is, each power that shows up in the multiple is a possible difference and its coefficient also counts how many overlaps you get.

But the reason this is more than just a random game of algebra is that in the frequency domain this is a straight dot product, so with some help of FFT to translate back and forth we're only paying `O(nlogn)`

A particularly vicious difficulty ramp.

Now ideally we don't want to make `k^2` FFTs here. And we don't have to. If we go back to the original problem I translated to this, if we just had one set of positions to find the minimal ring for, that's just one polynomial multiplication: the set converted multiplied to its own inverse! But that doesn't work for us as, like I pointed out above, we don't care about overlapping positions of the same letter.

But this is where this not just identifying all gaps, but also counting them helps. We can just remove the count of the gaps between every individual sets of letters to itself. So `O(k)` ultimately, or a static 7 for our particular problem.

And I think `O(k·n·logn)` is about as good as we'll possibly get it. But boy is that actually quite a bit harder to write.


Huzzah, we got there!