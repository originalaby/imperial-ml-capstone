# Week 7 reflection

## Which hyperparameters were tuned, and why
There are two kinds in this approach. The Gaussian process tunes its own each week: a length scale for every input, the overall scale and the noise level. The length scales get the most attention, because they show which inputs matter. In Function 2, x2's length scale sits at the upper limit, so the model treats it as irrelevant, and two of Function 8's eight inputs look the same. The noise level shows how much a single reading can be trusted.

The rest are set by hand: the step size of the local search, how far an exploration has to go, the UCB setting, and whether to model log(y), which helps for Functions 5 and 7. Step size and exploration distance came first, because they change the query directly.

## How tuning changed the queries
Mostly through step size. In week 5, a step of 0.26 on Function 8 overshot, so the next steps were cut to 0.15 and then 0.12, and week 6 gave a new best. The length scales also narrowed the search: Function 2's queries now vary x1 and largely ignore x2.

## Methods and trade-offs
Looking back, most of the listed methods have been used without much planning. The GP fits its own settings by maximum likelihood with random restarts. Choosing each query means scoring 300,000 random candidates, which is random search. Function 1 used grid search, both to fit the source model and to map where another source could hide. Step sizes are adjusted manually, and Bayesian optimisation is the outer loop that ties it all together. Hyperband wasn't an option, since it needs cheap partial evaluations and each query here is all or nothing.

The trade-offs were clear. A grid works in two dimensions but is impossible in eight. Random search is simple and robust but wasteful. Manual tuning is transparent but subjective, which is why I log every change to the plan.

## Limits that became clearer with more data
With 16 to 46 points per function, the model's weaknesses are easier to see. On Function 2, x1's length scale has hit the lower limit, so the model is chasing noise, and its leave-one-out score is only 0.43. Function 3 scores 0.02: 21 points aren't enough to pin down its settings, so one-input tests do the work instead. Function 4 is the most worrying. Its model reports almost no noise, yet two points 0.03 apart gave 0.64 and 0.08. That's why this week's query repeats the best point, to see whether the peak is real. Function 5 shows diminishing returns: three readings at the corner differ by less than 0.02.

## Larger data sets and complex models
A GP slows down badly as data grows, so with thousands of points a sparse GP or a tree-based model would make more sense. For neural networks, Hyperband becomes useful, because partial training is cheap and poor settings can be stopped early. A tool like Optuna would also save writing the search by hand.

## Thinking like a practitioner
This set-up is close to real work. Each query is expensive, the function is unknown, and some results are just noise. The main lessons for me: check a model before trusting it, write the plan down and log every change, and remember that a good validation score can still hide a blind spot. It's the same situation as the grid computing problem I described earlier in the course, where every run costs money and nobody can try every configuration.
