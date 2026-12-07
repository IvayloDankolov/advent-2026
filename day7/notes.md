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