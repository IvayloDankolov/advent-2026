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