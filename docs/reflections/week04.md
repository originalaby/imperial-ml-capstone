# Week 4 reflection

## Support vectors and rapid change

A few of my points sit right on the line between good and bad. The clearest is Function 1: the source at (0.63, 0.63) reads almost 2, yet a point only 0.05 away reads slightly negative. Function 2 is similar. The output shoots up as x1 goes from 0.58 to 0.71, then drops away again. When I fitted an RBF SVM to Function 4, with the top 30% labelled "good", its support vectors included the points just either side of that cut-off. They're useful because they show where the edge is: querying halfway between a good point and a nearby bad one narrows it down.

## Did I train a surrogate?

My main model is still a Gaussian process, because it tells me how uncertain each prediction is, which is what I use to decide where to explore. This week I also trained a small neural network ensemble on Functions 2, 4 and 8, to compare.

## Treating it as classification

Logistic regression can only draw a straight line, which is a problem when the good results sit in the middle, as they do in Function 4. Adding squared terms helped a lot, and the RBF SVM and the network did better again. The interesting part was the mistakes. On Function 8 the RBF SVM never called a bad point good, but it missed about half the good ones. Since only my best result counts, a wrong "good" just costs me one query, but missing a good region could cost me the best result. So I'd rather accept a few false positives.

## Which model guided my search

The GP. Linear regression is the easiest to understand and worked well on Function 8, which is nearly linear, but it did badly on Function 4. The network was more flexible but harder to interpret and fiddlier to tune. The GP gave me flexibility and something I could still read, since its length scales show which inputs matter.

## What the gradients showed

At Function 4's best point, the network's steepest gradients were for x3 and x4, and the GP agreed. So for Function 4's next exploitation step I'll nudge both up slightly. Elsewhere the two models disagreed, and on Function 8 they couldn't even agree whether x1 should go up or down. That makes sense near a peak, where the true gradient is close to zero, so I won't rely on gradients where the models disagree.

## How well the network found the boundary

It depended on how much data there was. On Function 2, with only 13 points, the network separated good from bad better than the other models, but with just four good points I wouldn't trust any boundary much. On Function 4 it caught nearly all the good points but also flagged several bad ones as good. Backpropagation gives how the output changes with each input, the same thing as the gradients above. In 2D I can just plot the boundary; in 4D or 8D, those gradients show which inputs push a point across it.

## Network versus simpler models

On Function 4 the network handled the curve far better than linear regression, with a leave-one-out R² of 0.88 against 0.33, and it was a bit better on Function 8 too. On Function 2, though, every network I tried did worse than just predicting the average. A bigger, lightly regularised network also overfit. In the end the GP beat the network on all three functions. With this little data, the extra flexibility wasn't worth the extra tuning or losing the uncertainty estimates.
