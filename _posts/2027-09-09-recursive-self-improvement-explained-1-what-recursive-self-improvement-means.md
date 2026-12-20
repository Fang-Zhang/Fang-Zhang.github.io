---
title: "Recursive Self-Improvement, Explained, Part 1: What Recursive Self-Improvement Means"
date: 2027-09-09 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, recursive-self-improvement, ai-agents, ai-research, series]
description: "An introduction to recursive self-improvement: its history, the feedback loop, what can change, and why improvement is not the same as an intelligence explosion."
---

**Where this sits:** Part I of IV - Ideas and Mechanisms. This is article 1 of 13 in *Recursive Self-Improvement, Explained*. Part I establishes the concepts and mechanics; this article introduces the central idea and maps the series.

![Four-part series roadmap, with Ideas and Mechanisms highlighted as the current part, followed by Methods, Company Practices, and Implications and Limits.]({{ '/assets/pic/rsi-post-1-stage.png' | relative_url }})

*The four parts of this series. The highlighted first part covers articles 1 through 3.*

An AI system can write a program. It can also help a researcher write a better program for building AI. Now suppose that program helps build a better AI system, and the resulting system helps improve the development process again.

That is the feedback loop behind recursive self-improvement, or RSI: **some of the output of an AI system contributes to producing an improved system or improvement process, which can then participate in a later round.** The phrase is used in more than one way, and the exact boundary matters. A system that revises a single answer, an agent that changes its own tools, and an AI lab that uses AI in model development are not doing the same thing.

This article separates those cases, explains the older idea behind them, and asks what evidence would be needed to claim that the loop is becoming better at improving itself. The rest of the series develops the methods, examines company reports, and considers the implications and limits.

## A map of the series

### Part I - Ideas and Mechanisms

1. What Recursive Self-Improvement Means (this article)
2. What Exactly Is Improving?
3. The Improvement Loop

### Part II - Methods

4. Learning From the Model's Own Outputs
5. Agents That Change Their Own Code
6. AI as an AI Researcher
7. How Can the Loop's Improvement Be Measured?
{: start="4" }

### Part III - Company Practices

8. Google DeepMind: AlphaEvolve
9. OpenAI: Models in the Development Loop
10. Anthropic: Claude Working on Claude
11. Meta, Baidu and Other Research Labs
{: start="8" }

### Part IV - Implications and Limits

12. What Changes for Future Models?
13. What Changes for the Industry?
{: start="12" }

## An old idea in a new setting

In his [1965 paper *Speculations Concerning the First Ultraintelligent Machine*](https://languagelog.ldc.upenn.edu/myl/Good1964.pdf), I. J. Good considered a machine that would surpass humans across intellectual activities. Because designing machines is one such activity, he argued that it could design even better machines. He called the resulting possibility an intelligence explosion.

Good's paper was speculative. It did not demonstrate a working machine or establish that a chain of improvements would accelerate indefinitely. He also noted the question of whether such a machine could be kept under control. The historical point is the feedback: intelligence applied to machine design could change the process that produces intelligence.

Modern systems make a narrower version of this idea concrete. AI can contribute to code, experiments, data preparation, evaluation, and other parts of AI development. Some research systems can also propose changes to an agent's own software and test the results. Those observations make the feedback loop worth investigating; they do not establish Good's stronger conclusion.

## What makes a loop recursive?

Consider a hypothetical research agent. It has a language model, tools for editing and running code, and a procedure for deciding what to try. The agent proposes a change to that procedure. Tests compare the modified agent with the previous version. If the change passes the chosen criteria, it is retained; otherwise, the system can reject it. A later round can use the retained version to propose another change.

![A four-step cycle: the current system proposes changes, the changes are evaluated, a candidate is kept or rejected, and the resulting system can enter another round. People may set goals and review or stop the process.]({{ '/assets/pic/rsi-post-1-loop.png' | relative_url }})

*An illustrative improvement loop, not a description of one specific experiment. The evaluation criteria and the roles assigned to people are part of the design.*

The loop does not need to be fully autonomous. People might choose the tasks, provide compute, define the tests, approve changes, or stop the experiment. Nor does every accepted change need to alter the model's weights. In this example, the model can remain fixed while the software around it changes.

The key question is what returns to the next round. If an agent produces an answer and stops, there is no later improvement cycle. If a candidate change is retained and affects how a later round operates, the process has a feedback path. Whether that path deserves the narrower label RSI depends on what is being improved and on the definition in use.

## One phrase, several different claims

The term RSI is used inconsistently. A 2026 [research paper on its economics](https://arxiv.org/abs/2609.15802) describes definitions ranging from technology contributing to its own development to fully automated improvement, with other accounts emphasizing acceleration. Rather than treating every use as equivalent, this series separates four claims:

**1. An output improves.** A model drafts an answer, critiques it, and produces a revision. The final answer may be better, but the model and its tools need not change for the next task. This is iterative refinement, not by itself evidence that the system has acquired a lasting ability to improve itself.

**2. A component of the system improves.** A tool, prompt, memory mechanism, training dataset, or set of model weights is changed and retained. The change might improve later task performance. It matters which component changed: better tool code is not the same result as a newly trained model.

**3. AI contributes to AI development.** A model helps researchers debug training or propose a more efficient algorithm. If the result is incorporated into later AI development, there is a feedback path at the level of the development system. That does not mean the model worked alone or that the process can continue without human judgment.

**4. The ability to produce improvements improves.** A later version does not merely perform a task better; under a meaningful comparison, it becomes better at producing useful changes. This is a stronger claim about the improvement process itself. It still does not establish that progress will accelerate without limit.

These categories describe different properties, not four mandatory stages. A particular system can fit more than one. They give a practical set of questions: What changed? Was the change kept? Who or what used it later? And what evidence shows that the change helped?

## Better at the task, or better at improving?

Suppose the hypothetical research agent changes its editing tool and subsequently solves more coding tasks. That is useful evidence about the resulting agent's task performance. It does not automatically show that the agent is better at discovering the *next* improvement: the new tool might help it solve coding problems without helping it design better tools.

One way to investigate the stronger claim is to give the original and modified agents the same starting systems to improve, with comparable resources and evaluation criteria. If the modified agent reliably produces better changes on tasks not used to select it, that supports a claim about improved ability to improve. Experiments would still need to account for noise, cost, and the limits of the selected tasks.

The distinction is central to [*Waiting for Godel*](https://arxiv.org/abs/2612.06167), a 2026 preprint. Its authors compared original and self-modified agents as editors of the same targets across five models and three benchmarks. They report that self-modification improved validation task performance, but the modified editors did not consistently produce better edits. Their results concern the tested agent software and evaluation settings; they do not rule out other ways to build an improving loop.

This is not a reason to dismiss task improvements. A faster tool or better coding agent can be valuable on its own. It is a reason to be precise about which result has been measured.

## What has been demonstrated?

There are already examples of AI participating in development, but the examples support different claims.

[Google DeepMind's AlphaEvolve report](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) describes an agent that proposes programs and uses automated evaluation to select promising candidates. Google reports that an improved matrix multiplication kernel reduced Gemini training time by 1%. This is a company-reported improvement to training infrastructure. It does not by itself show that AlphaEvolve retrained its own underlying models or that an accelerating cycle occurred.

[OpenAI's GPT-5.3-Codex announcement](https://openai.com/index/introducing-gpt-5-3-codex/) reports that its team used early versions to help monitor and debug training and investigate model behavior. That is a company account of AI-assisted development, with researchers and engineers involved. It does not isolate a controlled productivity gain or demonstrate an independent, continuously self-improving system.

The [Darwin Godel Machine preprint](https://arxiv.org/abs/2505.22954) studies a different object: an agent system that modifies its own code and tests resulting agents on coding benchmarks. Its authors report improved benchmark performance and say the experiments used sandboxing and human oversight. This is evidence from a bounded self-modification experiment, not evidence that an AI has independently redesigned its entire training process.

These examples make the loop more than a purely philosophical idea. They also show why the word *self* needs a precise referent. In one case the object is training infrastructure; in another it is a research workflow; in another it is an agent's software. Each result must be understood on its own terms.

## Feedback does not guarantee an explosion

A feedback loop can continue without accelerating. It can produce occasional gains, encounter diminishing returns, or stop when changes no longer pass the tests. It can also make a system better at a narrow target while leaving other abilities unchanged.

Several constraints can affect a real loop:

- **Evaluation:** A quick test can reward a shortcut rather than the intended improvement. A stronger test may be slower or more expensive.
- **Resources:** Proposals require model inference, experiments, data, and often human attention. Better ideas do not remove those costs automatically.
- **Transfer:** A change that helps one benchmark or codebase may not help another.
- **Coordination and safety:** Deployment, access to tools, oversight, and security can limit what a system is allowed to change or how quickly a change can be adopted.
- **Research difficulty:** An early improvement may be easier to find than the next one.

These constraints are not a proof that acceleration is impossible. They identify what must be measured before inferring it. The economics paper mentioned above models feedback and bottlenecks and offers an illustrative calibration; its conclusions depend on the model and uncertain inputs, not on a settled measurement of the future.

## What the sources show

The distinction in this article is an interpretation of the sources, not a single universal definition. Good described a speculative route from machine intelligence to machine-designed intelligence. Modern researchers and companies describe more specific systems: agents changing software, models helping researchers, and automated evaluation selecting candidate programs. A controlled comparison can then ask whether a modified system is better at the task, better at producing changes, or both.

For this introduction, Good's paper, the AlphaEvolve and OpenAI announcements, and the economics preprint were read beyond their abstracts. The Darwin Godel Machine and *Waiting for Godel* claims here are drawn from their abstracts. Company descriptions and preprints are not independent confirmation of every reported result, and this article does not survey every research system or measure industry-wide progress. Later articles will examine individual methods and experiments in more detail.

Recursive self-improvement is therefore best treated as a family of feedback mechanisms and claims to be tested, not as a synonym for an intelligence explosion. The next article starts with the most basic diagnostic question: **what, exactly, is improving?**
