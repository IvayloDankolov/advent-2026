# Day 7

Past the halfway mark now and looks like the ASCII train will be making a last stop before turning around.
Let's reveal it...

Boy, I sure hope the barrel of quantum uncertainty isn't some thinly veiled euphemism for feline torture.
That would be quite the sticky situation to *entangle* ourselves with.

Now, see, this may be jumping ahead but I just bet part 2 starts with the elves couldn't find the
backup shovel. Because no one in IT ever properly tests their backup systems before
a disaster actually happens.

Ah well, let's actually read what this is about

## Part one

I may be missing something obvious here, but the complexity of this seems beyond trivial?

The only actual danger is if you implement it fully recursively and blow up your stack on a really windy input.

But there's nothing to it, really. It's just `O(N)` based on the instruction count if you hashmap the ids so you can follow
quickly. 

Again, we are not writing a pretty parser for this, I don't care about constant time optimisations this year.

As for how to avoid your stack blowing up, you can obviously just compute globally in an iterative way, but to
limit it to just the dependency tree for `SHOVEL` you just roll your own stack/recursion.

Go forward, pushing dependencies without computing to a stack, then loop again and pop/compute them in the opposite order.

And that's part one all wrapped up.

## Part two

OK that's just lazy. I'm not even going to deign it with a comment.

Meh.

### Wait what now?

Well, our input X is tied to a node that doesn't exist. That's inconvenient.

Quick sanity check:
```
if id in locs: 
    print("Duplicate instructions for {id}:")
    print(locs[id])
    print(loc_string)
```

And you get a whole slew of things like:
```
Duplicate instructions for {id}:
Relative(dx=0, dy=206, t='WNBDH')
DB is between SCK and PH

Duplicate instructions for {id}:
Between(a='CTJNG', b='RBPGFV')
MFKCV is at 13175,14962
```

You sly, sly bastards, I see what you did there.

OK, so not only do we have things that are double cued, but also also some that aren't cued at all the traditional way,
and we'd have to discover by inverting a between or relative instruction.

Very cheeky plot twist on being careful what the input rules actually do and don't say. 
Now how do we actually do this efficiently?

Because we lose the graph ordering now we don't actually know for a fact which connections to follow forwards and which backwards.

I guess we have to compute the full neighbor graph now and breadth-first fill from the absolutely positioned items.

We could be very strict about efficient operation ordering here, or cheat because python sets are nicely optimised.

... And that resulted in absolutely nothing. 

### Superposition

Looks like I underestimated just how devious they would go today. This isn't even just a straightforward having to sometimes
resolve the operand backwards, they wen full arbitrary complexity linear equation.

Well, I'll keep the initial version of B committed separately, since it is fun, but there is no way in hell I'm hand rolling this.
I have no interest in reimplementing even more linear algebra. We're just going to scipy it.