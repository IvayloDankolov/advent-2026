# Day 5

Let's see if the difficulty ramp continues...

I wonder, is the magic smoke factory Medhi's office? Hopefully we don't end up disassembling the microwave to do some very OSHA-approved things with the high voltage transformer.

Oh no, not the `F A N C Y   M I C R O W A V E`. Don't you love having to do reachability analysis to figure out how not to overcook your breakfast burrito.

## Part one

OK what the hell. On want hand, surely you'd expect some kind of combinatorial explosion here (and you would get it exactly if all your buttons were append).

I do find it a bit strange that neither the example nor the puzzle input has multi-digit numbers. After all if that were true there's only a finite amount of possible buttons so your worst time would be effectively constant bound anyway.

But let's assume that's just part 1 easing us in.

Now, if the task had been generate all the possilbe numbers and not specifically "print their sum" it would be trivially cubic. After all it doesn't matter how quickly you generate them if you need to print up to `n^3` numbers.

Any hope of a speedup here would be any sort of global property that this does to the sum, but depending on your set of operations that's far from trivial.

For instance, if you just had append and backspace, backspace is inherently useless: it just undoes back to an already reachable number. But if you had multiplication or octal, it does let you reach new numbers, possibly. So you can't say it's either adding `0` or `x/10` to the current sum, it's somewhere in between depending on exact overlaps.

So a theoretical optimisation that exists for this should need some form of memory that grows somewhere inbetween `O(1)` and `O(n)` on each button press, like logarithmic. 

It's very questionable whether anything like that is possilbe given some overlap between the operations. Like, sure, for silly cases like append only, or having redundant buttons (`/10` and `bksp` together) you can either filter it down or straight up get a closed formula for any number of steps. But with arbitrary multiplication / floor division, not to mention octal, it gets, shall we say, spicy.

Let's start with doing it the dumb way instead.

### Button mashing

And by dumb way, naturally we will be doing it optimally so far as listing all the numbers can be optimal. Think of it as a directed (but not acyclic!) graph on the natural numbers, with 0 as the tree root. Each button encodes the transformation in an edge. Since we're askign specifically about everything we can reach with up to, not exactly 3 button presses, that directly translates to which vertices can we get to by walking up to 3 steps.

This lets us discard any cycles with BFS, because they'd just be wasted compute (e.g. `[9][bksp]` goes back to 0 so anything you can reach with the third press you've already done on the first one).

I do suppose they might consider the parsing side hard anyway, and sure you can make a very pretty streaming tokenizer + parser but regexes are linear anyway, and everyone loves them, am I right? Guys?

We are of course going to preparse them into nice lambdas because even going for maximally lazy I still have some standards for not making this an unreadable mess.

...

Aaand that's the star

## Part two: now with actual button mashing

Well boy aren't we glad we went for the breadth-first search. Putting a limit on the graph is beyond trivial, we just set everything `>=10000` as not a valid vertex.

This is effectively `O(N * M)`, or `O(N)` in this case since it's a fixed limit. I love doing nothing to shave 2 powers off of the algorithm.

`for -> while`, one extra inequality, and boom ,we have another star.