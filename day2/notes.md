I'm resisting the urge to refactor or add test runners so far. Surprisingly difficult at that, perhaps this Python intervention was indeed needed.

## Part one

Ah, so the North Pole residents overpoluted so much that they were the ones responsible for Fulgora, I see.

Not only that, they somehow erased indigo from the rainbow. The absolute bastards. roygbv sounds so much lamer.

Now, at the risk of overoptimising, because the waypoints aren't actual waypoints but just a modulo 6 ring, you pretty clearly don't need to actually know any global information, just the previous value to walk through in O(1) memory. 

There shouldn't really be any possible structure in the input that could let you go sublinear, since each letter always adds something between `[1,6]` to the final sum. So here goes...

OK, there must be some shorthand for:

```
distance = (target - curr) % 6
total += (distance if distance > 0 else 6)
```

`mod(t - c - 1, 6) + 1` maybe?

Yeah, that checks out. You need the `target == current` case to be one full rotation. For any other case the plus minus one is a no op since it doesn't cross 0.

Ding ding ding gold star. Now let's see if the modulo hacks end up costing us in part 2.


## Part two

Ah, now isn't that a lovely curveball. Part twos now officially back with a vengeance. It's not strictly speaking very complicated to figure this next bits out (I dare say it'll be intuitive to anyone who's done similar logic porblems before)

It IS one of those throw away your code part twos, but ultimately the "hacks" don't actually cost us because they confirm the central insight.

Now, the problem statement itself is pretty on the nose with telling you how to do it. Go for the greedy. And on these insignificant problem sizes you're more than fine going for the quadratic solution and calculating out the maximum on every step. You'll easily get your gold star.

But we can be even greedier. Maximally greedy! Also while AoC does spell out a working for you it doesn't actually tell you why that would really give you the global optimal value, when you're just maximising each stap. For that, let's go to the modulos from part one.

Here are two key observations:
1. Because there is no global state and only the current robot position matters for how much distance a move travels, reordering any part of the sequence other than the last move has no impact. You cannot "set up" anything in advance.
2. Any move to itself is a full trip around the modulo ring and scores the maximum 6. Combined with 1, you can never be more optimal than stacking every color together.

So that means the optimal solution is everything sorted in bands. And the greedy version will definitely always pick 6s if it can, so it works for that part. The only remaining question moves that have to be decided for optimality are how to move between each colour, and that's determined for us by starting on `r`. Obviously the most points you can get are to jump to whatever is 5 away (so 5 moves of 5), but if not all 6 colours are present in the instructions the same preferential order still works, because again things are local If you don't have 5, then 0 to 4 is still the biggest possible jump from anything to 4 (because 5 to 4 now no longer exists), and any future ones (1,2,3) are a bigger jump from 4 than 0 and 5 are. There is literally no way to "smarly" skip ahead.

Anyway, that's enough yap. With all 6 colors it's literally a static `25 + num_repeats * 6`. Technically repeats plus one since the initial red is also a repeat. But I bet they probably take out a random colour from everyone's input just to make it extra annoying to write it closed form. I'm wondering if I have the patience for it.

```scratchpad

missing red: same formula (we still have 5 5 jumps)
missing violet: 20 + num_repeats * 6 (every other jump is still a 5)
missing another colour: some (5, 4, 5, 5) sequence or 19 + num_repeats * 6

missing multiple: here be dragons
```

Honestly, this is too much of a pain in the ass. I'm happy just feeding the present colours in the right order to part 1, there is no way any closed form of this is going to be any less of a pain in the ass or even be that much quicker on hardware.


**Star 2 get!** And that's our writeup.

I'm not doing too well on the lazy thing, going so far as to abstract the alphabet in a variable and write comments. The horror!