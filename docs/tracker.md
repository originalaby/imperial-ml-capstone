# Query tracker

Every weekly query with its prediction, result and reasoning. Generated from `tracker/capstone_bo_tracker.xlsx` by `src/export_tracker.py`; edit the spreadsheet, not this file.

## Best value after each week

| Function | W1 | W2 | W3 | W4 | W5 | W6 | W7 | W8 | W9 | W10 | W11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.71e-16 | 7.71e-16 | 1.98 | 1.98 | 1.998 | 1.998 | 1.998 | 1.998 | 1.998 | 1.998 |  |
| 2 | 0.7362 | 0.7362 | 0.7362 | 0.7362 | 0.7362 | 0.7362 | 0.7362 | 0.7362 | 0.7362 | 0.7362 |  |
| 3 | -0.00664 | -0.00664 | -0.00014 | -0.00014 | -0.00014 | -0.00014 | -0.00014 | -0.00014 | -0.00014 | -0.00014 |  |
| 4 | 0.2335 | 0.6441 | 0.6441 | 0.6441 | 0.6441 | 0.6441 | 0.6441 | 0.6651 | 0.6651 | 0.6674 |  |
| 5 | 2,306.4 | 2,931.7 | 3,608.4 | 4,440.5 | 4,440.5 | 4,440.5 | 4,440.5 | 4,440.8 | 4,443.8 | 4,483.0 |  |
| 6 | -0.6182 | -0.4888 | -0.4888 | -0.4888 | -0.473 | -0.473 | -0.2862 | -0.2862 | -0.2862 | -0.2862 |  |
| 7 | 1.71 | 2.016 | 2.016 | 2.016 | 2.016 | 2.669 | 2.669 | 2.985 | 2.985 | 3.17 |  |
| 8 | 9.823 | 9.837 | 9.845 | 9.947 | 9.947 | 9.952 | 9.964 | 9.966 | 9.966 | 9.966 |  |

## How well the predictions held up

| Week | Results within predicted range | New bests |
|---|---|---|
| 1 | 3 of 6 | 7 |
| 2 | 3 of 6 | 5 |
| 3 | 5 of 6 | 4 |
| 4 | 3 of 6 | 2 |
| 5 | 3 of 6 | 2 |
| 6 | 4 of 7 | 3 |
| 7 | 5 of 7 | 3 |
| 8 | 5 of 7 | 4 |
| 9 | 6 of 7 | 2 |
| 10 | 4 of 5 | 3 |

## Week 11

| Fn | Mode | Query | Predicted (range) | Actual | Vs prediction | New best? |
|---|---|---|---|---|---|---|
| 1 | Exploitation (refine) | `0.628540-0.628540` | 2 | pending |  |  |
| 2 | Exploitation | `0.699000-0.559000` | 0.593 (0.454 to 0.731) | pending |  |  |
| 3 | Exploitation (refine) | `0.515000-0.550000-0.450000` | -0.0005 | pending |  |  |
| 4 | Exploitation (one-input probe) | `0.413100-0.426500-0.354600-0.426200` | 0.585 (0.431 to 0.739) | pending |  |  |
| 5 | Exploitation (one-input step) | `0.640000-0.999999-0.999999-0.999999` | 4,586.0 (4,326.0 to 4,860.0) | pending |  |  |
| 6 | Exploitation (third reading at best) | `0.535000-0.338000-0.601000-0.892000-0.000000` | -0.386 (-0.464 to -0.309) | pending |  |  |
| 7 | Exploitation | `0.198000-0.117000-0.399000-0.295000-0.314000-0.680000` | 3.207 (3.091 to 3.327) | pending |  |  |
| 8 | Exploitation | `0.146000-0.107000-0.123000-0.135000-0.999999-0.568000-0.240000-0.586000` | 9.966 (9.965 to 9.968) | pending |  |  |

**Reasoning**

- **Function 1.** Week 10's fitted peak gave 1.964, lower than the best (1.99763), so keeping the width fixed was wrong: the source is narrower than the full model said. With five readings near the top, the width can now be fitted too. That fit matches all five readings exactly and puts the peak at (0.62854, 0.62854) with a value of 2.000. This query goes there. Function 1 is solved; this is the last bit of refinement, worth about 0.1%.
- **Function 2.** Week 10 in the main band gave 0.68, the highest reading there since the 0.736, and inside its range. The model's best guess for the band is about 0.59, with a lot of noise. This query sits right beside week 10's point, as another draw in the best part of the band. Only noise can beat 0.736.
- **Function 3.** Week 10's x3 = 0.47 gave -0.019, so x3 = 0.45 is best in both directions, as are x2 = 0.55 and x1 near 0.52. The curve through the x1 tests puts the top at x1 = 0.515, a whisker from the best point. This query goes there. Function 3 is at its ceiling of about 0; any change will be tiny.
- **Function 4.** Week 10 went to the top of the line search and gave 0.66738, a new best that matched the curve fit almost exactly (0.6673). The peak along that line is found. With three weeks left, the remaining question is whether the peak lies slightly off the line. This query nudges only x2 up by 0.005 from the best point. Function 4 is noise-free, so the result shows directly whether that direction helps.
- **Function 5.** Week 10 at x1 = 0.32 gave 4,482.97, up 39 in one week and the biggest gain at the corner so far. The rise is steepening, and the model now agrees that it continues. The brief says the yield has a single peak, so the search is a line search along x1: this query doubles to x1 = 0.64. If it's higher, the peak lies beyond; if lower, weeks 12 and 13 narrow in between 0.32 and 0.64.
- **Function 6.** Week 10's repeat of the best point gave -0.343, not the -0.286 from week 7, so Function 6 is noisy. Its two readings average -0.314, still the best spot found. The model's suggestions now point back to points already tested, which read -0.37 to -0.39. So this query takes a third reading at the best point, which has the highest average so far. Beating -0.286 needs some luck from the noise.
- **Function 7.** Week 10 gave 3.17, a new best inside the predicted range, after the model reversed direction. The model's local best is another short step (0.04): x2 up to 0.12, x3 up to 0.40 and x6 down to 0.68. It predicts 3.21.
- **Function 8.** Week 10 gave 9.96638, a hair below the best (9.96646): Function 8 has converged, with three readings in a row within 0.0001. This is another very short step (0.02) to the model's local best, predicted at 9.9665.

## Week 10

| Fn | Mode | Query | Predicted (range) | Actual | Vs prediction | New best? |
|---|---|---|---|---|---|---|
| 1 | Exploitation (refine) | `0.629350-0.625930` | 2.035 | 1.964 | n/a | No |
| 2 | Exploitation | `0.699000-0.557000` | 0.572 (0.427 to 0.718) | 0.6777 | Within | No |
| 3 | Exploitation (one-input step) | `0.520000-0.550000-0.470000` | -0.00096 (-0.0046 to 0.0027) | -0.01879 | Below | No |
| 4 | Exploitation (line search) | `0.413100-0.421500-0.354600-0.426200` | 0.667 | 0.6674 | n/a | Yes |
| 5 | Exploitation (one-input step) | `0.320000-0.999999-0.999999-0.999999` | 4,457.0 | 4,483.0 | n/a | Yes |
| 6 | Exploitation (repeat of best point) | `0.535000-0.338000-0.601000-0.892000-0.000000` | -0.396 (-0.479 to -0.314) | -0.3426 | Within | No |
| 7 | Exploitation | `0.204000-0.095000-0.369000-0.288000-0.313000-0.695000` | 3.08 (2.822 to 3.362) | 3.17 | Within | Yes |
| 8 | Exploitation | `0.144000-0.115000-0.125000-0.142000-0.999999-0.574000-0.238000-0.585000` | 9.967 (9.964 to 9.969) | 9.966 | Within | No |

**Reasoning**

- **Function 1.** Week 9 at the fitted centre gave 1.99763, a new best by a hair. There are now four readings within 0.005 of the top. Fitting the source's shape to just those four (keeping the width from the full model) puts the peak at (0.6294, 0.6259) with a value of about 2.035, and the fit matches all four readings closely. This query goes there. It's a refinement worth roughly 2%.
- **Function 2.** Week 9 gave 0.52, inside the predicted range. Every reading in the main band now lands between about 0.52 and 0.62 except the original 0.736, which looks increasingly like a lucky draw. The model's best is about 0.57 right next to that point. This query sits there; only noise could push it past 0.736.
- **Function 3.** Week 9's x2 = 0.50 gave -0.0009, below its range, so x2 = 0.55 is best on both sides. Every direction tested around the best point (x1 both ways, x2 both ways, x3 down) has come back slightly worse. The one direction left is x3 up, so this query moves x3 from 0.45 to 0.47. Function 3 is effectively at its ceiling; this just completes the check.
- **Function 4.** Week 9's second 0.01 step gave 0.607, lower than week 8's 0.665, so the step overshot. The three noise-free readings along that line (0.644, 0.665, 0.607) fit a curve that peaks about three-quarters of the way to week 8's point, at a value of about 0.667. This query goes to that top. The GP still can't represent the sharp peak, so the curve fit is the guide here, not the model.
- **Function 5.** Week 9 at x1 = 0.16 gave 4,443.78, a new best and the biggest gain at the corner so far (+2.97). The readings along x1 keep rising faster, and a curve through them predicts about 4,457 at x1 = 0.32. The GP still predicts a drop, but it has been wrong at the corner every week. I'm doubling the step again to x1 = 0.32.
- **Function 6.** Week 9 gave -0.368, close to week 8's -0.387, and both are well below the best of -0.286. The model predicts only -0.40 at the best point itself, so it thinks that reading was luck. This week repeats the best point exactly, as with Function 4. If it returns -0.286 again, Function 6 is noise-free and the last weeks should refine around it. If it comes back lower, the best was partly noise and Function 6 is at its practical limit.
- **Function 7.** Week 9's step towards x2 = 0 gave 2.73, lower than the best of 2.98, so that direction went too far. The refitted model now points the other way: x2 up slightly to 0.095, x3 up to 0.37 and x6 down to 0.70, a short step of 0.06. It predicts 3.08.
- **Function 8.** Week 9 gave 9.96635, a hair below the best of 9.96646. Function 8 has converged: changes are now in the fourth decimal place. This is another very short step (0.03) to the model's local best, which predicts 9.9667.

## Week 9

| Fn | Mode | Query | Predicted (range) | Actual | Vs prediction | New best? |
|---|---|---|---|---|---|---|
| 1 | Exploitation (refine) | `0.628300-0.629200` | n/a | 1.998 | n/a | Yes |
| 2 | Exploitation | `0.698000-0.609000` | 0.58 (0.427 to 0.734) | 0.5217 | Within | No |
| 3 | Exploitation (one-input step) | `0.520000-0.500000-0.450000` | 0.00028 (7e-05 to 0.00049) | -0.00086 | Below | No |
| 4 | Exploitation (tiny step) | `0.418000-0.424000-0.346000-0.420000` | 0.435 (0.176 to 0.695) | 0.6066 | Within | No |
| 5 | Exploitation (one-input step) | `0.160000-0.999999-0.999999-0.999999` | 4,427.0 (4,368.0 to 4,488.0) | 4,443.8 | Within | Yes |
| 6 | Exploitation | `0.537000-0.388000-0.657000-0.866000-0.000000` | -0.372 (-0.468 to -0.276) | -0.3681 | Within | No |
| 7 | Exploitation | `0.252000-0.000000-0.307000-0.275000-0.332000-0.742000` | 3.061 (2.682 to 3.494) | 2.726 | Within | No |
| 8 | Exploitation | `0.146000-0.110000-0.117000-0.148000-0.999999-0.566000-0.238000-0.574000` | 9.967 (9.964 to 9.97) | 9.966 | Within | No |

**Reasoning**

- **Function 1.** Week 8's check of the top-right corner read 4.5e-144, exactly what the strong source alone predicts there. No square left could hide a source strong enough to beat 2.0, so Function 1 has exactly the two sources the brief describes, and it's solved. From now on it only refines. This query is the fitted centre of the strong source, (0.6283, 0.6292), a whisker from the best point (0.628, 0.629). Any change will be tiny.
- **Function 2.** Week 8's exploration at (0.88, 0.15) gave 0.16, well below range, so low x2 is poor in the second band and the main band at x1 = 0.70 is the place to be. The model puts its best guess there, at about 0.58, and treats much of the spread as noise. This query sits between the best readings in that band. Beating 0.736 would need some luck from the noise.
- **Function 3.** Week 8 raised x2 to 0.60 and gave -0.0006, the second-best reading so far but not quite the best (-0.00014 at x2 = 0.55). This week tests the other side: x2 down to 0.50, with x1 and x3 unchanged. The model leans the same way. The best is already within 0.00014 of the likely ceiling of 0, so any gain is tiny.
- **Function 4.** Week 8's 0.01 step gave 0.665, a new best and far above the model's prediction. Function 4 is noise-free, so that gain is real: the peak rises in that direction. This query takes another 0.01 step the same way. The model still can't represent a peak this sharp, so its prediction isn't a useful guide here.
- **Function 5.** Week 8 at x1 = 0.08 gave 4,440.81, a new best. Along the corner, x1 = 0, 0.01, 0.02, 0.04 and 0.08 gave 4,440.48, 4,440.49, 4,440.49, 4,440.53 and 4,440.81, so the rise is speeding up. The readings are noise-free and keep beating the model, which predicts a drop. I'm doubling the step to x1 = 0.16 to see how far the rise goes.
- **Function 6.** Week 8 gave -0.387, inside its range but worse than the best of -0.286, so continuing week 7's direction went too far. The refitted model now predicts only -0.40 at the best point itself, so it thinks part of that -0.286 was luck from the noise. Its local best is a short step (0.08) partway along the week 7 direction. It predicts -0.37, so a new best is possible but unlikely.
- **Function 7.** Week 8 gave 2.98, a new best almost exactly as predicted (3.00). Moving along the ridge between the two good points worked. The model's local best is a short step (0.09) further along it: x1 up to 0.25 and x2 down to 0. It predicts 3.06.
- **Function 8.** Week 8 gave 9.9665, a new best as predicted. Gains are now a few thousandths a week, so Function 8 has essentially converged on its local maximum. This is another short step (0.04): x2 and x4 up slightly, x8 down. It predicts 9.967.

## Week 8

| Fn | Mode | Query | Predicted (range) | Actual | Vs prediction | New best? |
|---|---|---|---|---|---|---|
| 1 | Exploration (last hiding place) | `0.950000-0.950000` | n/a | 4.49e-144 | n/a | No |
| 2 | Exploration | `0.880000-0.150000` | 0.494 (0.378 to 0.609) | 0.1607 | Below | No |
| 3 | Exploitation (one-input step) | `0.520000-0.600000-0.450000` | -0.01 (-0.0212 to 0.0011) | -0.000604 | Within | No |
| 4 | Exploitation (tiny step) | `0.414000-0.422000-0.353000-0.425000` | 0.381 (0.102 to 0.66) | 0.6651 | Above | Yes |
| 5 | Exploitation (one-input step) | `0.080000-0.999999-0.999999-0.999999` | 4,435.0 (4,403.0 to 4,468.0) | 4,440.8 | Within | Yes |
| 6 | Exploitation | `0.523000-0.384000-0.709000-0.851000-0.000000` | -0.322 (-0.437 to -0.208) | -0.3871 | Within | No |
| 7 | Exploitation | `0.198000-0.070000-0.331000-0.285000-0.320000-0.730000` | 2.998 (2.653 to 3.387) | 2.985 | Within | Yes |
| 8 | Exploitation | `0.148000-0.102000-0.125000-0.128000-0.999999-0.559000-0.236000-0.601000` | 9.964 (9.954 to 9.974) | 9.966 | Within | Yes |

**Reasoning**

- **Function 1.** Week 7's small step to x1 = 0.626 gave 1.968, lower than 1.998, so the peak sits close to (0.628, 0.629) and the refinement is done. This is Function 1's last exploration week. The only place a source strong enough to beat 2.0 could still hide is the top-right corner (x and y both above 0.88), and this query sits inside it. A reading near zero would confirm there are just the two sources the brief describes, strong and weak, and Function 1 is solved.
- **Function 2.** Week 7 in the main band gave 0.56, inside the predicted range, so the band around x1 = 0.70 averages about 0.6 and the 0.736 was probably a lucky reading. The second band at x1 = 0.88 gave 0.62 at x2 = 0.45 but only 0.42 at x2 = 0.78, which hints that lower x2 is better there. This exploration tests that with x2 = 0.15. The model says x2 doesn't matter and expects about 0.49, but F2 is noisy and the model has overfitted x1.
- **Function 3.** Week 7's lower x3 (0.42) gave -0.006, worse than the best of -0.00014 at x3 = 0.45, so x3 is close to right. That leaves x2, which hasn't been tested on its own at x1 = 0.52. This query raises only x2, from 0.55 to 0.60. The best is already within 0.00014 of the likely ceiling of 0, so Function 3 is effectively solved and any gain will be tiny.
- **Function 4.** Week 7 repeated the best point and returned exactly 0.6440935667248735 again, so Function 4 has no noise. The peak is real and very sharp: points 0.03 and 0.05 away score 0.08 and 0.23. The model can't represent a peak this narrow, so it predicts only 0.38 even right next to the best, and its local suggestions aren't trustworthy at this scale. This query takes a tiny step of 0.01 in the direction opposite to week 5's drop. If it's higher, the peak lies that way; if lower, the best point is very close to the top.
- **Function 5.** Week 7 at x1 = 0.04 gave 4,440.53, a new best. Along the corner, x1 = 0, 0.01, 0.02 and 0.04 gave 4,440.481, 4,440.486, 4,440.494 and 4,440.533, so output keeps rising slowly with x1. The model disagrees (it predicts 4,435), but the readings are noise-free and consistent, so I'm following them to x1 = 0.08. Gains are still only hundredths.
- **Function 6.** Week 7 gave -0.286, far above the predicted range and a big new best (from -0.473). Raising x2 and x3 and setting x5 to 0 was the right direction. The model's local best continues that way with a step of the same size (0.12): x2 up to 0.38, x3 up to 0.71 and x4 down to 0.85. It predicts -0.32, below the new best, because it treats part of the jump as noise, but the range reaches -0.21.
- **Function 7.** Week 7's exploration gave 2.57, inside its range and nearly as good as the best of 2.67. That suggests a ridge running from the best point towards low x1 and x2, not two separate peaks. Week 8 exploits along it: the model's local best sits between the two good points, with x2 at 0.07 and x6 at 0.73. It predicts 3.00, with a range from 2.65 to 3.39, so even the bottom of the range roughly matches the best.
- **Function 8.** Week 7 gave 9.9635, a new best inside the predicted range. Gains are now around 0.01 a week, so Function 8 is converging on a strong local maximum, which the brief says is enough. The model's local best is a short step (0.06): x5 to the upper limit, x4 up a little and x8 down a little. It predicts 9.964, about the same as the best.

## Week 7

| Fn | Mode | Query | Predicted (range) | Actual | Vs prediction | New best? |
|---|---|---|---|---|---|---|
| 1 | Exploitation (refine source centre) | `0.626000-0.629000` | n/a | 1.968 | n/a | No |
| 2 | Exploitation | `0.700000-0.630000` | 0.613 (0.499 to 0.727) | 0.5608 | Within | No |
| 3 | Exploitation (one-input step) | `0.520000-0.550000-0.420000` | -0.0042 (-0.0391 to 0.0307) | -0.006237 | Within | No |
| 4 | Exploitation (repeat of best point) | `0.410000-0.420000-0.360000-0.430000` | 0.306 (0.01 to 0.602) | 0.6441 | Above | No |
| 5 | Exploitation | `0.040000-0.999999-0.999999-0.999999` | 4,439.0 (4,412.0 to 4,466.0) | 4,440.5 | Within | Yes |
| 6 | Exploitation | `0.535000-0.338000-0.601000-0.892000-0.000000` | -0.485 (-0.583 to -0.388) | -0.2862 | Above | Yes |
| 7 | Exploration | `0.049000-0.012000-0.309000-0.306000-0.312000-0.596000` | 2.179 (1.216 to 3.902) | 2.573 | Within | No |
| 8 | Exploitation | `0.146000-0.080000-0.130000-0.092000-0.993000-0.557000-0.231000-0.645000` | 9.965 (9.936 to 9.995) | 9.964 | Within | Yes |

**Reasoning**

- **Function 1.** Week 6's check of the top-left corner read 2.7e-316, effectively zero, so no third source is hiding there. The only place one could still hide is the top-right corner (x and y both above 0.88), which is the target for the week 8 exploration. Week 7 is an exploitation week. The fitted centre of the main source is (0.628, 0.629), exactly where week 5 scored 1.998, so there's almost nothing left to gain. Moving from (0.63, 0.63) to (0.628, 0.629) helped slightly, so I'm taking one more small step in x1 in the same direction. I expect about 2.0.
- **Function 2.** Week 6's exploration at x1 = 0.88 gave 0.62, well above the predicted 0.38, so there's a real second band there. It still didn't beat the best of 0.736. The model now puts its highest prediction, about 0.61, along x1 = 0.70 and says x2 barely matters. It also treats much of the spread between readings as noise, which suggests the 0.736 was partly a lucky reading. This query stays in the main band at x1 = 0.70 with x2 = 0.63, between the two best readings. A new best needs some luck from the noise.
- **Function 3.** Week 6's corner gave -0.17, far below its range, so that corner is poor. x1 is now settled close to 0.52. The model is still unreliable here (leave-one-out score near 0), but it rates x3 as the input that matters most and leans towards slightly lower x3. So this is a one-input test: x3 down from 0.45 to 0.42, with x1 and x2 unchanged.
- **Function 4.** Week 6's gap search gave -9.21, almost exactly as predicted, so the model is right about F4 away from the peak and there's no sign of a second peak. That supports keeping week 8 as exploitation, as agreed. The open question is the peak itself: in week 5, a point 0.03 from the best scored 0.08 against the best's 0.644. This week I'm repeating the best point exactly. If it returns 0.644 again, F4 isn't noisy and the peak is just very sharp, so the next steps should be tiny. If it comes back lower, the 0.644 was partly noise. The model itself expects about 0.31.
- **Function 5.** Week 6 at x1 = 0.02 gave 4,440.494, a new best by a tiny margin. At the corner, x1 = 0, 0.01 and 0.02 gave 4,440.481, 4,440.486 and 4,440.494, so output creeps up as x1 rises. This step continues to x1 = 0.04. Any gain is a few hundredths of a unit: Function 5 has effectively converged.
- **Function 6.** Week 6 gave -0.614, below the predicted range and worse than the best of -0.473. Lowering x3 to 0.46 was the wrong direction. The refitted model now suggests raising x2 to 0.34 and x3 to 0.60, with x5 at 0. Its best prediction (-0.485) is slightly below the current best, so the best reading may have been helped by noise, and a further gain is unlikely but possible.
- **Function 7.** Week 6 gave 2.67, a new best and inside the predicted range, so the week 2 region keeps improving. Week 7 is Function 7's planned exploration week. The usual far search (the best optimistic score at least 0.35 away) picked a point with x2 near 0 and x6 near 1, which looks like week 4's region that scored only 0.30. So I took the far point with the best predicted value instead: x1 and x2 near 0, x6 at 0.60, and the middle inputs close to the best point. It's 0.35 from any data and predicts 2.18, with a range up to 3.90.
- **Function 8.** Week 6 gave 9.952, a new best inside the predicted range, so the shorter step worked. The model's local best is another short step (0.12): x2 down to 0.08, x4 up to 0.09, and x7 up a little. It predicts 9.965.

## Week 6

| Fn | Mode | Query | Predicted (range) | Actual | Vs prediction | New best? |
|---|---|---|---|---|---|---|
| 1 | Exploration (search for a third source) | `0.030000-0.970000` | n/a | 2.71e-316 | n/a | No |
| 2 | Exploration | `0.880000-0.450000` | 0.379 (0.268 to 0.49) | 0.6221 | Above | No |
| 3 | Exploration | `0.999000-0.019000-0.775000` | -0.0129 (-0.0919 to 0.0661) | -0.1729 | Below | No |
| 4 | Exploration (gap search) | `0.608000-0.073000-0.394000-0.509000` | -9.15 (-10.64 to -7.66) | -9.21 | Within | No |
| 5 | Exploitation | `0.020000-0.999999-0.999999-0.999999` | 4,439.0 (4,414.0 to 4,465.0) | 4,440.5 | Within | Yes |
| 6 | Exploitation | `0.526000-0.261000-0.464000-0.928000-0.047000` | -0.465 (-0.528 to -0.402) | -0.6144 | Below | No |
| 7 | Exploitation | `0.250000-0.207000-0.344000-0.291000-0.326000-0.802000` | 2.202 (1.712 to 2.831) | 2.669 | Within | Yes |
| 8 | Exploitation | `0.135000-0.142000-0.158000-0.000000-0.986000-0.558000-0.211000-0.625000` | 9.965 (9.931 to 9.999) | 9.952 | Within | Yes |

**Reasoning**

- **Function 1.** Week 5 at the source centre gave 1.998, a new best by under 1%, so the peak is found. For this exploration week I fitted the readings the main source can't explain: they all fit a second source of the same width at (0.42, 0.42), but its readings are negative, so it can't beat 2. I then checked where a third source strong enough to beat 2 could still hide without showing up in any reading. Only about 1% of the square is left, in the top-left and top-right corners. I'm checking the top-left corner, which has the most room and is furthest from any data.
- **Function 2.** Week 5's x2 test in the good band gave 0.54, below the predicted range, so x2 = 0.33 isn't better and F2's noise is large. Across x1 the readings show three bumps: around 0.44 (about 0.23), 0.70 (the best band) and 0.88 (0.42). The 0.88 bump has only two readings, so this exploration checks it with a new x2. The model expects about 0.38, so a new best is unlikely, but it's the least-tested promising area left.
- **Function 3.** Week 5's step to the top of the x1 curve gave -0.003, worse than the best of -0.00014 at x1 = 0.52, so the best x1 is close to 0.52 and the curve was thrown off by noise. For this exploration week I'm going to the corner the model is least sure about (high x1, low x2), 0.54 from any existing point. It predicts -0.013 with a wide range that reaches above 0. The model is still weak here, so this mainly tests a region we know nothing about.
- **Function 4.** Week 5 gave 0.08, far below the predicted 0.67, just 0.03 from the best point (0.644). So close to the peak, F4 is either much sharper than the model thinks or noisy, which fits the brief's warning about local optima. As agreed, week 6 still explores. The single largest gap is a corner the model expects at about -30, so instead I took the most promising point among the big gaps: at least 0.40 from any data. It predicts -9.2, but the model's smooth view of F4 is now in doubt, which is the reason to look.
- **Function 5.** Week 5 at x1 = 0 gave 4,440.48, the same as x1 = 0.01 (4,440.49). The brief says Function 5 has one peak, and the corner is higher than every point around it, so the corner is almost certainly the maximum. Any further gain is a fraction of a percent. This query keeps exploiting with a small x1 step between the two corner readings.
- **Function 6.** Week 5 gave -0.473, a new best and inside the predicted range. I'm following the model's local best again: x3 down a little to 0.46, x4 up to 0.93 and x5 up to 0.05, a short step of 0.06. It predicts -0.465, a small gain that's within the noise.
- **Function 7.** Week 5's exploration gave 0.34, inside its wide range, so that region (high x2) is poor too. After three far explorations, the week 2 region is still the only good one. Week 6 exploits it: the model's local best lowers x3, x4 and x6 slightly from the best point (2.02). It predicts 2.20, with a range from 1.71 to 2.83.
- **Function 8.** Week 5 gave 9.918, below the predicted range and lower than the best of 9.947. The model over-predicted a step of 0.26, so this week's step is shorter (0.15). The main changes are x5 up to 0.99, x6 down to 0.56, and x2 and x3 up slightly. It predicts 9.965.

## Week 5

| Fn | Mode | Query | Predicted (range) | Actual | Vs prediction | New best? |
|---|---|---|---|---|---|---|
| 1 | Exploitation (refine source centre) | `0.628000-0.629000` | n/a | 1.998 | n/a | Yes |
| 2 | Exploitation | `0.703000-0.330000` | 0.745 (0.683 to 0.807) | 0.5436 | Below | No |
| 3 | Exploitation (one-input step) | `0.495000-0.550000-0.450000` | n/a | -0.002982 | n/a | No |
| 4 | Exploitation | `0.398000-0.414000-0.379000-0.445000` | 0.669 (0.505 to 0.834) | 0.08092 | Below | No |
| 5 | Exploitation | `0.000000-0.999999-0.999999-0.999999` | 4,446.0 (4,382.0 to 4,512.0) | 4,440.5 | Within | No |
| 6 | Exploitation | `0.536000-0.262000-0.516000-0.913000-0.023000` | -0.461 (-0.545 to -0.377) | -0.473 | Within | Yes |
| 7 | Exploration | `0.158000-0.813000-0.641000-0.331000-0.363000-0.976000` | 0.721 (0.198 to 2.622) | 0.342 | Within | No |
| 8 | Exploitation | `0.242000-0.108000-0.134000-0.000000-0.961000-0.462000-0.169000-0.511000` | 9.994 (9.944 to 10.04) | 9.918 | Below | No |

**Reasoning**

- **Function 1.** Week 4's exploration at (0.05, 0.55) read about -1e-108, much weaker than the 1e-80 at (0.083, 0.403), so the second source isn't up toward the top-left. Under the plan, week 5 is an exploitation week, so I'm querying the fitted centre of the known source, (0.628, 0.629). It's only 0.002 from the week 3 point, so I expect about 1.98 again and a gain under 1%. Mainly it confirms the peak before Function 1 explores again in week 6. No range: the source model underestimates the peak, so its prediction isn't useful here.
- **Function 2.** Week 4's check just above the good band, at (0.76, 0.30), gave 0.17, well below the predicted 0.51. That makes three poor explorations in a row (0.03, 0.02 and 0.17), and together they show how narrow the good band at x1 = 0.7 is: the model now says the output changes within about 0.05 of x1. Week 5 is an exploitation week. I'm keeping x1 in the band (0.703) and testing a lower x2, 0.33, which is also where the model's best prediction is. It predicts 0.745, only just above the best of 0.736, and the function is noisy, so this mostly tests whether x2 matters.
- **Function 3.** Raising x1 to 0.58 made things worse (-0.032), so the best x1 lies between 0.45 and 0.58. A curve through the three x1 tests (0.45, 0.52 and 0.58) peaks at x1 = 0.495, at about 0, which is the ceiling for this function. I'm querying that point with x2 and x3 unchanged. The GP still predicts its own data poorly, so I'm not using it.
- **Function 4.** Week 4's far query gave -12.2, inside the predicted range. With week 3's -9.1, that's two explorations that came back poor and landed where the model said they would. The model is very reliable here (leave-one-out score 0.98) and sees one broad hill with every input around 0.4. Week 5 is an exploitation week, so I'm following the model's local best: x3 up from 0.36 to 0.38, x4 up from 0.43 to 0.445, and x1 and x2 slightly lower. That matches the week 4 gradient test, which pointed to raising x3 and x4. It predicts 0.67, against a best of 0.644.
- **Function 5.** Week 4 gave 4,440, a new best inside the predicted range. Every week has climbed toward the corner, and I'm now at it: x2, x3 and x4 are at the upper limit and x1 is at 0.01. The only room left is x1, so I'm moving it to 0. The model expects about 4,446, so Function 5 is probably close to its maximum. If this is lower, the peak sits at x1 slightly above 0.
- **Function 6.** Week 4's exploration gave -1.20, below the predicted range, so that corner (low x1, x2 and x5, high x3 and x4) is poor and shows no sign of a second peak. Week 5 is an exploitation week. I'm following the model's local best: x2 up to 0.26 and x3 down to 0.52, with the other inputs close to the best point. It predicts -0.46, against a best of -0.489. That gain is smaller than the noise (about plus or minus 0.08), so one result alone won't prove much.
- **Function 7.** Week 4's new region gave 0.30, below the predicted range, so that area (low x1, x2 and x5, high x3 and x6) is poor. Under the strategy, week 5 is Function 7's second exploration week in a row. This query goes somewhere quite different: x2 high at 0.81 instead of near 0, with x6 still high. It's 0.55 from any existing point, the biggest gap the model can find. It predicts 0.72 with a very wide range, and the top of that range would beat the best of 2.02.
- **Function 8.** Week 4 gave 9.947, a new best and very close to the predicted 9.929. The model has landed inside its predicted range in three of the four weeks (leave-one-out score 0.99), so I'm following its local best again. The main changes are x5 up to 0.96, x6 down to 0.46, x8 down to 0.51, x1 up to 0.24 and x4 down to 0. The step is about the same size as week 4's. It predicts 9.994.

## Week 4

| Fn | Mode | Query | Predicted (range) | Actual | Vs prediction | New best? |
|---|---|---|---|---|---|---|
| 1 | Exploration (second source) - agreed deviation | `0.050000-0.550000` | n/a | -1.2e-108 | n/a | No |
| 2 | Exploration | `0.760000-0.300000` | 0.508 (0.321 to 0.695) | 0.1727 | Below | No |
| 3 | Exploitation (one-input step) | `0.580000-0.550000-0.450000` | n/a | -0.03215 | n/a | No |
| 4 | Exploration | `0.004000-0.417000-0.627000-0.550000` | -9.8 (-12.58 to -7.02) | -12.16 | Within | No |
| 5 | Exploitation | `0.010000-0.999999-0.999999-0.999999` | 3,959.0 (3,094.0 to 5,067.0) | 4,440.5 | Within | Yes |
| 6 | Exploration (moved from week 5) - agreed deviation | `0.205000-0.030000-0.970000-0.944000-0.002000` | -0.77 (-1.07 to -0.47) | -1.196 | Below | No |
| 7 | Exploration | `0.093000-0.003000-0.665000-0.548000-0.041000-0.998000` | 1.29 (0.44 to 3.75) | 0.3033 | Below | No |
| 8 | Exploitation | `0.116000-0.065000-0.114000-0.022000-0.912000-0.649000-0.201000-0.622000` | 9.929 (9.852 to 10.01) | 9.947 | Within | Yes |

**Reasoning**

- **Function 1.** Week 3 found the source: the query at (0.63, 0.63) returned 1.98, up from about 1e-15. Refitting the source model puts its centre at (0.628, 0.629), only 0.002 from that query, and the source is narrow (width about 0.018), so I'm already at about 99% of its peak and refining would add under 1%. The refit also shows something new. The model explains every positive reading to within about half an order of magnitude, except one: (0.083, 0.403) reads 1e-80, where the known source predicts 1e-243. Something else must be producing that signal, so there is a second positive source on the left side. The brief mentions strong and weak sources, and I can't yet tell whether this one is stronger. So I'm exploring toward it, about 0.15 from that reading, on the side toward the empty top-left and away from the negative readings in the lower middle. A stronger reading than 1e-80 means I'm getting closer. This is a deviation from the plan, which said exploit once a signal was found; agreed before submitting.
- **Function 2.** Under the strategy, Function 2 explores in weeks 3 and 4. Week 3's query at (0.05, 0.85) gave 0.023, so the low-x1 corner is poor, as was the high-x1 strip in week 2. The GP says the output changes quickly along x1, so I'm checking the untested x1 range just above the good band at x1 = 0.7. Of the unexplored x1 ranges, this one has the highest optimistic estimate; the others, around x1 = 0.24 and 0.5, have optimistic estimates below the current best of 0.736. The GP predicts about 0.51. A result near or above 0.7 would mean the good band is wider than thought, or a separate peak sits next to it.
- **Function 3.** Raising x1 from 0.45 to 0.52 improved the result from -0.0066 to -0.00014, very close to 0, which is probably the best possible value since the output is the negative of a side-effect count. I'm continuing the same one-input change, raising x1 to 0.58 and keeping x2 and x3 fixed. The GP still predicts its own data poorly, so I'm not relying on it. If this is worse, the best x1 lies between 0.52 and 0.58; if it reaches 0, I've found the optimum for this direction.
- **Function 4.** Under the strategy, Function 4 explores in weeks 3 and 4, because the brief describes it as full of local optima. Week 3's exploration at very low x3 gave -9.07, even worse than the predicted -5.1, which supports the picture of a single bowl. This week I'm checking a different region further from the centre: very low x1, with x2, x3 and x4 at middle values, about 0.5 from the best point. The GP predicts about -9.8, so a new best is very unlikely; the aim is to check for a second peak the smooth model can't see. If this also comes back poor, I'll suggest reviewing Function 4's remaining exploration weeks.
- **Function 5.** Week 3 gave 3,608, a new best inside the predicted range. The output keeps rising toward the edge of the space, and the model now recommends pushing x2, x3 and x4 all the way to the boundary, with x1 low. x1 has very little effect, so I'm setting it to 0.01. The prediction is about 3,960 (roughly 3,100 to 5,100). If the result is lower, the peak sits just inside the corner and I'll step back.
- **Function 6.** Week 3 gave -0.530, inside the predicted range but below the best of -0.489. After refitting, the GP predicts nowhere better than the current best (its best local prediction is -0.492), and its noise estimate, about plus or minus 0.08, is larger than any gain left. So an exploitation query would add almost nothing. I've brought forward the exploration planned for week 5 and will exploit in week 5 instead, so the total number of explorations is unchanged. This point is 0.45 from any existing data, with low x1, x2 and x5 and high x3 and x4. The GP predicts about -0.77, but its optimistic estimate could beat the current best. Agreed deviation before submitting.
- **Function 7.** Under the strategy, Function 7 explores in weeks 4 and 5. Week 3's attempt to combine the two good regions gave 1.82, below the best of 2.02, so the idea that they lie on one ridge looks weaker. This query goes to a genuinely new region, about 0.52 from any existing point: very low x1, x2 and x5, with high x3 and x6. The GP's prediction is 1.3, but with a wide range of roughly 0.4 to 3.8, and the upper end would beat the current best.
- **Function 8.** Week 3's test changed only x8, from 0.89 to 0.60, and the output moved by just 0.008, as the model predicted. So x8 matters very little, as suspected. The GP's predictions have now landed inside the predicted range three weeks running, so I'm following its local optimum: x5 up to 0.91, x6 down to 0.65, and small increases in x1 and x3. The expected gain is small, to about 9.93, which fits the brief's advice that a strong local maximum is a reasonable target here.

## Week 3

| Fn | Mode | Query | Predicted (range) | Actual | Vs prediction | New best? |
|---|---|---|---|---|---|---|
| 1 | Exploration (testing the source model) | `0.630000-0.630000` | n/a | 1.98 | n/a | Yes |
| 2 | Exploration | `0.050000-0.850000` | 0.205 (-0.036 to 0.446) | 0.02334 | Within | No |
| 3 | Exploitation (local probe) | `0.520000-0.550000-0.450000` | n/a | -0.00014 | n/a | Yes |
| 4 | Exploration | `0.517000-0.458000-0.033000-0.373000` | -5.13 (-7.04 to -3.22) | -9.066 | Below | No |
| 5 | Exploitation | `0.030000-0.930000-0.999999-0.999999` | 3,340.0 (2,600.0 to 4,200.0) | 3,608.4 | Within | Yes |
| 6 | Exploitation | `0.480000-0.250000-0.600000-0.970000-0.010000` | -0.434 (-0.572 to -0.296) | -0.5303 | Within | No |
| 7 | Exploitation (planned: climb the region found in week 2) | `0.040000-0.240000-0.360000-0.310000-0.330000-0.890000` | 2.16 (1.72 to 2.7) | 1.824 | Within | No |
| 8 | Exploitation (one-input test) | `0.020000-0.030000-0.050000-0.020000-0.750000-0.800000-0.200000-0.600000` | 9.895 (9.81 to 9.98) | 9.845 | Within | Yes |

**Reasoning**

- **Function 1.** Week 2's reading at (0.79, 0.79) was 1e-36, far weaker than the 1e-15 at (0.73, 0.73), so the source is not up and to the right. That miss turned out to be useful. With five positive readings near the top-right lead, I fitted a simple model of a single narrow source, where the reading falls off with the square of the distance. It fits all five closely, and when I leave out any one point and refit, the centre stays at about (0.63, 0.63) and the model predicts the missing reading well. So I'm querying the centre directly. The source looks very narrow and there's a negative reading just 0.05 away at (0.65, 0.68), so the result could still be dragged down by the negative feature, but a strong positive reading here would be my first real find in this function.
- **Function 2.** Under our strategy, Function 2 explores in weeks 3 and 4, because the brief warns of local optima. Week 2's query showed the high-x1 strip is poor. The GP's length scale for x1 is very short, meaning the output can change quickly along x1, so a narrow peak could hide in any x1 range I haven't sampled. The largest unsampled range is x1 below 0.14, and the top-left of the square has no data at all, so I'm querying (0.05, 0.85), about 0.42 from the nearest point. The GP predicts about 0.2, with large uncertainty. A result near or above 0.7 would reveal a second good region; a low result rules out that side. The x2 test inside the x1 = 0.7 band moves to week 5.
- **Function 3.** Week 2's step from my best point gave -0.032, worse than the best of -0.0066, so I overshot: the peak along that line is close to (0.45, 0.55, 0.45). Rather than going further the same way, I'm probing a different direction. This query changes only x1, raising it from 0.45 to 0.52, and keeps x2 and x3 at the best point's values. The GP also leans toward higher x1 here, but it still predicts its own data poorly, so I'm treating it as a hint. Changing one input at a time tells me clearly whether x1 matters near the peak.
- **Function 4.** Under our strategy, Function 4 explores in weeks 3 and 4, because the brief describes it as full of local optima. Its two exploitation steps have both beaten their predictions, reaching 0.644. For exploration, I searched for the point at least 0.35 away from the best with the highest optimistic estimate (UCB). That point keeps x1, x2 and x4 near their good values but drops x3 almost to 0, a region with no nearby data. The GP predicts about -5, well below the best, so a new best is unlikely. The value of this query is checking the model where it is least certain: if the result is much better than predicted, the single-bowl picture is wrong and other peaks are more likely. Next week's exploration will go further from the centre.
- **Function 5.** Week 2 gave 2,932, a new best inside the predicted range but below its centre, which suggests I'm getting close to the peak. x3 and x4 are now at the edge of the allowed range, so the remaining room is in x2 and x1. The model says x2 still matters and favours a slightly higher value, and that x1 matters very little but should be low. So I'm keeping x3 and x4 at the boundary, raising x2 from 0.88 to 0.93 and lowering x1 to 0.03. The prediction is about 3,300.
- **Function 6.** Week 2 gave -0.489, a new best and very close to the predicted -0.47. After overestimating in week 1, the GP was accurate this time, so I can follow it more closely. Its optimum still points the same way: x4 toward 1 and x5 toward 0, with x2 a little higher and x3 a little lower than now. I'm stepping most of the way toward it. The prediction is about -0.43.
- **Function 7.** The exploration paid off. The second region gave 2.016, a new best that beats the 1.71 from my original region. Refitting with this point, the GP's best guess now combines the two: the very low x1 from my week 1 best, with the other inputs close to the new point, including the high x6 of about 0.89. That suggests the two good points may sit on the same broad ridge rather than being separate peaks. The prediction is about 2.2, with a range of roughly 1.7 to 2.7. Under our strategy this is the planned exploitation week for Function 7; it explores again in weeks 4 and 5.
- **Function 8.** Week 2 gave 9.837, only a small gain and below the predicted range, so returns are clearly flattening. I'm close to a local maximum, which the brief says is a reasonable target for this function. This is a good moment for the test I planned: I've been holding x8 fixed because the model rates it as unimportant, but I've never checked. This query changes only x8, from 0.89 to 0.60, and keeps everything else at the best point. The GP expects a slight improvement. If the output barely moves, x8 really doesn't matter. If it moves a lot, there's an interaction the model has missed.

## Week 2

| Fn | Mode | Query | Predicted (range) | Actual | Vs prediction | New best? |
|---|---|---|---|---|---|---|
| 1 | Exploration (following a weak lead) | `0.790000-0.790000` | n/a | 1.14e-36 | n/a | No |
| 2 | Exploration | `0.950000-0.500000` | 0.39 (0.17 to 0.61) | 0.03105 | Below | No |
| 3 | Exploitation (direct reasoning, GP not used) | `0.420000-0.500000-0.520000` | n/a | -0.03159 | n/a | No |
| 4 | Exploitation (small step) | `0.410000-0.420000-0.360000-0.430000` | 0.45 (0.28 to 0.62) | 0.6441 | Above | Yes |
| 5 | Exploitation | `0.100000-0.880000-0.990000-0.990000` | 3,400.0 (2,400.0 to 4,900.0) | 2,931.7 | Within | Yes |
| 6 | Exploitation (partial step) | `0.520000-0.170000-0.680000-0.900000-0.030000` | -0.47 (-0.64 to -0.3) | -0.4888 | Within | Yes |
| 7 | Exploration (second region) | `0.240000-0.210000-0.400000-0.320000-0.310000-0.900000` | 1.5 (0.8 to 2.8) | 2.016 | Within | Yes |
| 8 | Exploitation (local refinement) | `0.020000-0.030000-0.050000-0.020000-0.750000-0.800000-0.200000-0.890000` | 9.91 (9.86 to 9.96) | 9.837 | Below | Yes |

**Reasoning**

- **Function 1.** The centre of the square gave -0.0072, my strongest negative reading so far. Along with the -0.0036 at (0.65, 0.68), that suggests a negative sink in the middle, which I want to avoid. My only positive lead is still (0.73, 0.73). Its neighbours up-left and down-right read about 25 orders of magnitude weaker, only about 0.15 away, so the source must be very close to that point. The one direction I haven't tested is up and to the right, away from the sink, so I've stepped there. If the reading gets stronger, I'll keep going that way. If it gets weaker, the source is more likely just to the right of or below (0.73, 0.73).
- **Function 2.** Week 1 gave 0.736, a new best, which confirms the good band at x1 = 0.7. But the brief warns this function is noisy and can trap you in a local optimum, and nothing with x1 above 0.88 has been sampled yet. The 0.42 reading at x1 = 0.88 hints that values may rise again on that side. The GP predicts about 0.39 here, with large uncertainty (plus or minus 0.22), so a second high band is possible. Since only my best result counts, a poor result here costs nothing, and finding a second peak early leaves time to climb it. The test of whether x2 matters within the x1 = 0.7 band can wait a week.
- **Function 3.** Week 1 gave -0.0066, a big jump from -0.035 and much better than predicted. Since the output is the negative of a side-effect count, 0 is probably the best possible value, so I may already be close. The GP can no longer predict its own data points, so I'm not using it here. Instead I'm continuing in the direction that just worked (slightly lower x1 and x2, higher x3) with a shorter step. x3 stays well below the 0.77+ range where results were poor. If this is worse, I've overshot, and next week I'll try a point between the two.
- **Function 4.** Week 1 gave +0.233, the first positive value and far better than the predicted -1.8. The GP had the direction right but underestimated how high the peak is. It's still very accurate on the existing data, and it now suggests a point only about 0.05 away, predicted around 0.45. I'm taking that small step, because near the top of a peak a large step can easily overshoot.
- **Function 5.** Week 1 gave 2,306, more than double the previous best and inside the predicted range. That confirms the output rises toward the high end of x3 and x4. The model now points even closer to that corner, and x1 matters very little. I'm moving x3 and x4 to 0.99, just inside the boundary, and lowering x1 slightly. The prediction is around 3,400. If the result is lower, the peak sits just inside the corner and I'll step back.
- **Function 6.** Week 1 improved the score from -0.714 to -0.618, but that was below the GP's range and closer to the more cautious linear model. So the GP had the direction right but was too optimistic about the size of the gain. Its optimum still lies the same way: lower x1, x4 toward 1 and x5 toward 0. I'm taking another partial step in that direction. If the result falls short of the prediction again, I'll rely more on the linear model's estimate of how much is left to gain.
- **Function 7.** Week 1 gave 1.71, a new best and close to the prediction, but the best point nearby is only expected to add a little (about 1.8). Hyperparameter landscapes often have more than one good region, so I searched for the best predicted point at least 0.35 away from my current best. The GP found a separate region it rates quite highly: predicted about 1.5, with a range of roughly 0.8 to 2.8, so it could beat 1.71. Testing it now tells me whether there is a second peak while I still have enough queries left to follow it up.
- **Function 8.** Week 1 gave 9.823, inside the GP's range, while the linear model's 10.7 was too high. So from here on I'm trusting the GP. This query pushes x1, x2 and x4 closer to 0, keeps x7 at 0.20, and raises x5 from 0.60 to 0.75. x3 moves up slightly to 0.05, following the GP's local optimum. I'm holding x6 and x8 at the best point's values, since they seem to matter least. The GP predicts only a small gain, to about 9.91, which fits the brief's advice to aim for a strong local maximum in this function.

## Week 1

| Fn | Mode | Query | Predicted (range) | Actual | Vs prediction | New best? |
|---|---|---|---|---|---|---|
| 1 | Exploration | `0.420000-0.464000` | n/a | -0.007172 | n/a | No |
| 2 | Exploit + test hypothesis | `0.710000-0.530000` | 0.6 (0.53 to 0.67) | 0.7362 | Above | Yes |
| 3 | Cautious exploitation | `0.450000-0.550000-0.450000` | -0.047 | -0.00664 | n/a | Yes |
| 4 | Confident exploitation | `0.440000-0.420000-0.380000-0.390000` | -1.8 (-2.5 to -1.1) | 0.2335 | Above | Yes |
| 5 | Exploitation | `0.150000-0.900000-0.950000-0.950000` | 1,600.0 (800.0 to 3,300.0) | 2,306.4 | Within | Yes |
| 6 | Partial step toward GP optimum | `0.590000-0.140000-0.780000-0.820000-0.050000` | -0.4 (-0.59 to -0.21) | -0.6182 | Below | Yes |
| 7 | Cautious exploitation | `0.040000-0.450000-0.270000-0.260000-0.380000-0.750000` | 1.8 (1.3 to 2.5) | 1.71 | Within | Yes |
| 8 | Local refinement | `0.056000-0.066000-0.023000-0.039000-0.600000-0.801000-0.200000-0.893000` | 9.87 (9.7 to 10.04) | 9.823 | Within | Yes |

**Reasoning**

- **Function 1.** Strongest negative reading so far. With the -0.0036 at (0.65, 0.68), the middle of the square looks like a negative sink. The only positive lead is still (0.73, 0.73).
- **Function 2.** The stripe at x1 = 0.7 holds. x1 matters much more than x2.
- **Function 3.** Big jump. Outputs are negated side-effect counts, so 0 is probably the ceiling. GP now unreliable (negative leave-one-out).
- **Function 4.** Peak is higher and sharper than the GP expected. Direction right, height underestimated.
- **Function 5.** Within range. Climbing toward the high x3/x4 corner confirmed.
- **Function 6.** Improved, but closer to the cautious linear model (-0.71) than the GP. Half step was the right call.
- **Function 7.** Within range. Model earns more trust; gains flattening.
- **Function 8.** Within GP range. Linear model's 10.7 was too optimistic.
