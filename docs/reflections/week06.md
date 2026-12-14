# Week 6 reflection

## Progressive feature extraction
Function 1 is the clearest example of building understanding in layers. The first layer was a simple model of one narrow source, which found the main peak at (0.63, 0.63). Some readings didn't fit that model, and when they were fitted on their own, they pointed to a second, much weaker source at (0.42, 0.42). That matches the brief, which mentions both strong and weak sources. With both sources in place, a third step became possible: working out where another source strong enough to beat 2.0 could still be hiding. Only about 1% of the square was left, and this week's query checks the biggest of those corners. A reading close to zero is the likely result. Function 2 went the same way, from scattered points, to "only x1 matters", to three separate bumps along x1.

## LeNet and incremental gains
LeNet spent years reading small images of digits before the same ideas grew into modern vision systems. Most weekly progress here is small too: Function 6 went from -0.489 to -0.473, and Function 1 from 1.98 to 1.998. Function 5 shows where small steps run out. It has given the same value, 4,440, for two weeks, so there's nothing left to climb. The bigger gains have come from changing the method, like the source model for Function 1, not from taking more of the same steps.

## Depth, cost and overfitting
Function 4 raised a similar trade-off. Its model scored 0.98 on leave-one-out validation, which looked very reliable. But a point just 0.03 away from the best came back at 0.08, not the predicted 0.67. The model had learned the overall shape and smoothed over the detail near the peak, so a good validation score was hiding a blind spot. Because of that, this week's exploration went ahead as planned, and the decision to drop the week 8 exploration is back under review. Function 8 had the opposite problem: a step of 0.26 overshot, so this week's step was cut to 0.15, much like lowering a learning rate.

## Building blocks
Pooling was the most useful idea. Pooling gives up fine detail to get a more stable result, and the Function 4 model did the same thing, averaging away a sharp peak. Convolution has a close match too. The Function 1 source model works like a fixed-size filter, and the map of where a source could hide is that filter slid across the whole square. Even the loss function has an equivalent: modelling log(y) for Functions 5 and 7 decides which errors matter most.

## Benchmarking success
Andrea Dunbar's interview had several points that apply here. She said AI isn't the answer to everything, and that physics and standard signal processing often work well. Function 1 proves that: a simple physical model worked where the general model failed. Her always-on device runs a cheap check all the time and only wakes the CNN when it's needed. The query budget should work the same way, going where it can still change the outcome. Function 5 has converged, so the attention goes to Functions 4, 7 and 8. She also said that what changes is what's interesting in an image, and the same is true of the data: the results that surprise the model, like Function 4's 0.08, teach the most.

So success isn't just the best value found. All eight functions have beaten their starting data, but only three of the six week 5 predictions landed inside their predicted ranges. That gap between prediction and result is now tracked alongside the scores.
