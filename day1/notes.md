Alrighty. I'd better set up a hello world before we actually open the problem.

OK, I somehow ended up feeling so lazy I circled back into writing a bash shortcut. At least it's not a multi-environment runner and benchmarker this time, pinky promise.

## Part a

Jason from NotJustBikes would be sad. Why would you ever abandon trains?

Well, as for the problem itself, I mean it's about as classic as it gets. Using builtin hashmaps feels like cheating because it just does the job in liner time (amortized), but it's not like you'd be unaware that this can be done quickly if you've ever done speed coding competitions.

And we have our first star. Now, if you wanted to tune this as nastily as possible, and aassuming the implicitly small set of possible ids holds, you could O(n) sort with a counting sort, then manually implement max3 with 3 temporary registers.

Needless to say I'm not doing that. Slap some list comprehensions on this bad boy.

I guess if we're doing this lazily we're not beating the FP allegations. Although I did include a for loop in there for the hashmap, just for nostalgia's sake.

## Part b

I mean, I'm not sure what I expected. It IS day 1 after all. Sometimes AoC gives you a slap on the wrist for making hasty assumptions and sometimes you just reverse the inequality sign, as it were.

Star get, I suppose.