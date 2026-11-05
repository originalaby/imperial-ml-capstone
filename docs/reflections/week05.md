# Week 5 reflection

## Hierarchical feature learning
A deep network learns simple features in its early layers and combines them later. My approach has followed a similar order, though I didn't plan it that way. I first worked out which inputs matter: Function 2 depends mostly on x1, and Function 8 barely responds to x8. Function 3 shows it best this round. Three one-input tests on x1 gave me a curve, and I queried its peak at x1 = 0.495 before touching x2 or x3. The idea gave me a name for this coarse-to-fine approach more than it changed it.

## AlexNet and incremental gains
AlexNet's jump came from changing the approach, not tuning the old one. My two biggest jumps came the same way. Function 1 went from about 1e-15 to 1.98 once I replaced the GP with a model of a single source, and Function 7 found a better region by exploring in week 2. Everything else has been small, steady gains from exploitation, such as Function 8 rising from 9.82 to 9.95. Small steps refine what I already know; big gains need a new view of the problem.

## Depth, complexity and the exploration trade-off
With 13 queries per function, my budget is fixed, like a compute budget. In week 4 all five explorations came back worse than my best, which is the price of information. Function 4 is the clearest case. Both far queries landed where the model predicted, so more exploring mostly tells me what the model already knows, like adding layers to a model that already fits. I plan to keep one more exploration in week 6, aimed at the largest unsampled gap, and exploit in week 8. Last week's experiment showed the same: on Function 2's 14 points, small neural networks predicted worse than a simple GP.

## Building blocks
Gradients helped most. Last week I estimated the gradient at Function 4's best point, and it said raise x3 and x4. This week's query does exactly that. I also treat the leave-one-out score as a validation loss: it decides how far I trust each model, which is why I follow the GP closely on Function 8 (0.99) and not at all on Function 3 (0.06). Step size works like a learning rate. My week 4 step on Function 3 overshot, so this week I stepped back to the curve's peak.

## Framework
My code is closer to rapid prototyping, like PyTorch. I write a script each week, and I built a custom model for Function 1 when the standard one failed. The process around it is becoming more structured: a shared toolkit, a tracker of predictions against results, a written plan and a deviation log. Giovanni Liotta took a similar path, from Google's ready-made vision API to his own network.

## Benchmarking success
Liotta's interview changed how I judge progress. He quoted Cruyff: a player touches the ball for three minutes out of 90 and should be judged by the other 87. Most of my queries don't produce a new best either, so I judge them by what they rule out. Liotta also found that networks trained on professional footage didn't work on parents' phone videos of youth games. Function 1 showed the same: a generic model can fail on unusual data. So I benchmark each function against its own starting point and noise. All eight have improved on their initial best, Function 5 from 1,089 to 4,440 and Function 4 from -4.03 to 0.64. I also check how often results land inside the predicted range, and I don't trust gains smaller than the noise (Function 6 this week).
