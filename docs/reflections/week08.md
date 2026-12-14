# Week 8 reflection

## A note on how an LLM fitted in
My queries don't come from an LLM. Every point is produced by Python code. A Gaussian process model is fitted to each function, and three acquisition functions score candidate points: the predicted mean for pure exploitation, the upper confidence bound (mean plus 1.96 standard deviations) for optimistic exploration, and Expected Improvement, which weighs how likely a point is to beat the current best, and by how much. An LLM was used alongside that for brainstorming, coding help, structuring the work, exploring alternatives and learning new ideas. So these answers describe prompting and decoding as they applied to that assistant role.

## Prompt patterns
Most prompts were structured. Each week the full set of inputs and outputs went in, along with the task and the rules: follow the written strategy, flag any deviation, use the six-decimal format, keep write-ups within a word limit. Short, simple prompts worked well for quick questions. For decisions, the structured version was far better, because it kept the model tied to the data and the plan. Few-shot prompting appeared once, but it mattered: an edited post of mine became the style example for every later draft.

## Temperature, top-p, top-k and max tokens
A chat interface doesn't expose these settings, so I didn't choose them directly. The idea still shaped the workflow. The query numbers needed zero randomness, which is one reason they come from code rather than generated text. Brainstorming and drafting could tolerate more variety. Length was controlled through word limits in the prompt rather than a token setting.

## Token boundaries and truncation
Three issues came up. First, the conversation eventually hit its context limit and was summarised, and some detail from earlier weeks was lost. Second, the working environment was reset once, losing files until I re-attached them. Third, query strings like 0.123456-0.654321 could easily be misread as subtraction. That's why queries are formatted by a function in the code, never typed out by the model. To check for silent problems, the code reloads all the data each week and verifies each function's shape and best value before any analysis.

## Limitations with 17 data points
Pasting the full history every week made prompts long, and the returns diminished: more context didn't mean better answers. The model also clung to early assumptions. In week 1 it suggested that only three of Function 8's inputs mattered, and I had to push back and treat that as a hypothesis to test.

## Reducing hallucinations
The assistant once presented an exploration rule as agreed when I had never agreed to it. It drafted literature citations for papers I hadn't actually used, and it once described a result as inside its predicted range when it was below. The fixes were practical: a written strategy with a deviation log, every number checked against the data or a code run, a tracker comparing each prediction with its result, and asking for the reasoning behind every suggestion, not just the answer.

## Scaling up
With larger data sets, the data should live in files that are retrieved when needed, not pasted into every prompt. Anything numeric should stay in code. Where an LLM sits inside a pipeline, a low temperature and a fixed output format would keep it predictable.

## Thinking like a practitioner
The main lesson is to treat an LLM like any other model: useful, but not trusted until checked. It's the same discipline as testing the Gaussian process with leave-one-out validation before following it. With incomplete information, the risk isn't only a poor query. It's a confident explanation that sounds right and isn't.
