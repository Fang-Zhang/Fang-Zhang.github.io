---
title: "Reasoning in LLMs, Explained (9/9): One Reported Distillation Run Used 10% of the GPU Hours of Its RL Comparison"
date: 2027-08-04 06:00:00 +1300
categories: [Tech, AI/ML]
tags: [LLM reasoning, DeepSeek-R1, Qwen3, Llama, distillation, reinforcement learning, series]
description: "What three technical reports disclose about reasoning training, a check of one reported comparison, and the lessons from nine parts."
---

A reasoning model is not produced by one switch labelled "reasoning." It is usually the result of a sequence: a base model, selected examples, training objectives, evaluation rules, and a decision about how much computation to spend on an answer.

Three reports expose different pieces of that sequence. DeepSeek describes a reinforcement-learning experiment and a separate, multi-stage release model. Qwen describes a four-stage pipeline and a comparison between two ways to train a smaller model. Meta describes filtering and verifying generated reasoning traces as part of Llama 3 post-training. Their methods overlap, but the reports do not provide a controlled competition between companies.

The quantitative example below re-computes numbers from the [Qwen3 Technical Report, version 1](https://arxiv.org/html/2505.09388v1#S4.T21). The model scores and GPU-hours are the authors' reported results, not a local reproduction. The arithmetic runs on a 32-core CPU without a GPU. The Qwen2.5 and toy results in the series recap are earlier local experiments, not tests of Qwen3, DeepSeek-R1 or Llama 3.

![Reported accuracy and continuation GPU hours for two Qwen3 training routes](/assets/pic/reason-9-disclosures.png)
_The same off-policy-distilled Qwen3-8B checkpoint starts both continuations. Accuracy is the report's average across 64 samples per AIME problem. The displayed GPU-hours are the report's continuation comparison, not a full accounting of the teacher and shared checkpoint._

## DeepSeek: distinguish the experiment from the release model

The [original DeepSeek-R1 report](https://arxiv.org/html/2501.12948v1#S2.SS2) describes **R1-Zero** as reinforcement learning applied to DeepSeek-V3-Base without a preliminary supervised fine-tuning stage. The reward system includes rule-based accuracy and format rewards. The authors report that AIME 2024 average pass@1 rose from **15.6% to 71.0%** during that run. Their majority-vote result at the final checkpoint was 86.7% with 64 samples, a different inference budget from pass@1.

R1-Zero is not the whole R1 recipe. The [full R1 pipeline](https://arxiv.org/html/2501.12948v1#S2.SS3) begins with thousands of cold-start examples, proceeds through reasoning RL, collects filtered examples for another supervised stage, and then applies a further RL stage. The report describes roughly 600,000 reasoning examples and 200,000 other examples for that intermediate supervised dataset.

The distinction changes the claim. R1-Zero is evidence that the authors' RL procedure improved a particular base model on their evaluation; the released R1 pipeline is a combination of methods. The before-and-after trajectory is not an ablation of every component, and the report's numbers are not a reproduction on a laptop.

## Qwen: a teacher changes the cost question

The [Qwen3 report](https://arxiv.org/html/2505.09388v1#S4) describes four flagship stages: long-chain cold-start training, reasoning RL, fusion of thinking and non-thinking modes, and general RL. For smaller models, it also describes distillation from stronger teachers. On-policy distillation uses student-generated sequences while training against teacher output distributions; it is not simply keeping a teacher's final answer.

Table 21 compares two continuations from the **same off-policy-distilled Qwen3-8B checkpoint**, concentrating on math and code queries. On AIME 2024, the starting checkpoint scored 55.0%, the RL continuation 67.6%, and the distillation continuation 74.4%. The corresponding AIME 2025 values were 42.8%, 55.5%, and 65.5%. The report averages 64 sampled answers per question; each year's AIME set has 30 questions.

The same table reports 17,920 GPU-hours for the RL continuation and 1,800 for on-policy distillation. That is **10.0%** of the reported RL figure. It does not follow that distillation is always cheaper or better: the teacher, the prior checkpoint, data preparation, sampling and implementation all matter. The table does not itemize the cost of training the teacher or shared starting checkpoint, so the ratio is not an end-to-end cost comparison. The branches also use different methods and training configurations, not an isolated change to one hyperparameter.

Coverage adds a useful qualification. For AIME 2024, the report lists pass@64 as 90.0% at the start and after RL, and 93.3% after distillation. For AIME 2025, the values are 83.3%, 83.3%, and 86.7%. The authors' reported RL continuation improved average single-sample accuracy without changing the displayed pass@64 on either set. Distillation improved both measurements in this particular comparison. With only 30 problems per set, a change of one problem shifts the coverage score by about 3.3 percentage points; neither difference establishes a general law.

Later training can change what a model is good at. In the same report's [stage comparison](https://arxiv.org/html/2505.09388v1#S4.T22), the Qwen3-32B thinking-mode AIME 2024 score is 83.8 after reasoning RL, 81.9 after mode fusion, and 81.4 after general RL; instruction-following scores improve across those stages. That is a sequence of reported checkpoints, not proof of what caused the change or a controlled estimate of an unavoidable trade-off.

## Llama: reasoning traces inside a broader recipe

The [Llama 3 report](https://arxiv.org/html/2407.21783v1#S4.SS3.SSS3) describes generating multiple step-by-step solutions and filtering them by correct answer. It also describes model-based self-verification and using reward models to filter reasoning traces. Its broader post-training pipeline includes supervised fine-tuning and preference optimization in multiple rounds.

This is not the same disclosure as a clean reasoning-only ablation. The report gives a category labelled **"Reasoning and tools"** as 21.19% of its final helpfulness supervised examples; that combined category cannot be treated as the share devoted to reasoning alone. The comparison here uses only the model-reasoning part of the report, not tool use. The three reports also differ in model size, data, evaluation, and stated purpose. Their reported benchmark scores cannot answer which company's training method is best.

## Recompute the published comparison

The following standard-library script transcribes Qwen's Table 21, subtracts the starting checkpoint, and computes the reported continuation-hours ratio. `pass64_24` and `pass64_25` are the parenthesized pass@64 values in that table. `pp` means percentage points. The numbers are transcribed from the report; running the script checks the arithmetic, not the underlying experiment.

`reason9.py`:

```python
# reason9.py -- arithmetic on Qwen3 Technical Report v1, Table 21.
# Reported values, not locally measured model scores.
rows = {
    'starting checkpoint': {'aime24': 55.0, 'aime25': 42.8, 'pass64_24': 90.0, 'pass64_25': 83.3, 'gpu_hours': None},
    'RL continuation':     {'aime24': 67.6, 'aime25': 55.5, 'pass64_24': 90.0, 'pass64_25': 83.3, 'gpu_hours': 17920},
    'on-policy distill':  {'aime24': 74.4, 'aime25': 65.5, 'pass64_24': 93.3, 'pass64_25': 86.7, 'gpu_hours': 1800},
}
base = rows['starting checkpoint']
for name, r in rows.items():
    hours = '-' if r['gpu_hours'] is None else str(r['gpu_hours'])
    print(f"{name:20s} AIME24={r['aime24']:4.1f} AIME25={r['aime25']:4.1f} "
          f"pass64={r['pass64_24']:4.1f}/{r['pass64_25']:4.1f} GPUh={hours}")
    if r['gpu_hours'] is not None:
        print(f"{'change vs start':20s} AIME24={r['aime24']-base['aime24']:+.1f}pp "
              f"AIME25={r['aime25']-base['aime25']:+.1f}pp "
              f"pass64={r['pass64_24']-base['pass64_24']:+.1f}/"
              f"{r['pass64_25']-base['pass64_25']:+.1f}pp")
rl = rows['RL continuation']['gpu_hours']
dist = rows['on-policy distill']['gpu_hours']
print(f'distillation / RL continuation GPU hours: {dist/rl:.3f} ({100*dist/rl:.1f}%)')
print('Teacher-training and shared-checkpoint costs are not itemized in this table.')
```

Output:

```text
starting checkpoint  AIME24=55.0 AIME25=42.8 pass64=90.0/83.3 GPUh=-
RL continuation      AIME24=67.6 AIME25=55.5 pass64=90.0/83.3 GPUh=17920
change vs start      AIME24=+12.6pp AIME25=+12.7pp pass64=+0.0/+0.0pp
on-policy distill    AIME24=74.4 AIME25=65.5 pass64=93.3/86.7 GPUh=1800
change vs start      AIME24=+19.4pp AIME25=+22.7pp pass64=+3.3/+3.4pp
distillation / RL continuation GPU hours: 0.100 (10.0%)
Teacher-training and shared-checkpoint costs are not itemized in this table.
```

The unchanged RL pass@64 values and the higher single-sample averages can coexist: a model can put more probability on solutions it already sometimes produced. The table is consistent with that explanation, but the aggregate scores alone do not reveal which individual problems changed or prove why the probabilities shifted.

## Nine parts, one set of distinctions

1. [Measurement]({{ site.baseurl }}/posts/reason-1-what-reasoning-is-and-how-it-is-measured/): single-answer accuracy and pass@k answer different questions; a small answer space can make coverage look flattering.
2. [Written steps]({{ site.baseurl }}/posts/reason-2-chain-of-thought-and-self-consistency/): on 200 GSM8K problems, the local Qwen2.5-1.5B prompt conditions scored 15.0% direct and 63.5% with steps; that is a comparison of complete prompts, not proof that every extra step helps.
3. [Verifiers]({{ site.baseurl }}/posts/reason-3-search-with-verifiers/): on the four-operation toy, a process verifier selected 74.3% correct from 16 candidates; a weak verifier could make selection worse.
4. [Training on traces]({{ site.baseurl }}/posts/reason-4-training-on-filtered-reasoning-chains/): a correct final digit did not guarantee a correct intermediate chain, and the small Qwen fine-tuning differences were not clearly separated from noise.
5. [Verifiable rewards]({{ site.baseurl }}/posts/reason-5-policy-gradient-with-verifiable-rewards/): group-relative updates can train from answer checks, but the three toy baseline variants were not reliably separated with three seeds.
6. [Coverage]({{ site.baseurl }}/posts/reason-6-what-rl-adds-to-reasoning-coverage/): the toy model's one-sample accuracy rose while its high-sample all-steps-correct coverage fell; reliability and coverage can move in opposite directions.
7. [Test-time computation]({{ site.baseurl }}/posts/reason-7-test-time-compute/): the local 1.5B model scored 47.0% at a 200-token chain budget and 63.5% at 400, but truncation, forced continuation, and parsing changed together.
8. [Faithfulness]({{ site.baseurl }}/posts/reason-8-reasoning-faithfulness/): changing a supplied toy scratchpad digit redirected many answers; agreement among generated answers did not establish reasoning faithfulness.
9. **Disclosures:** a company's recipe is a chain of interventions, and a favorable cost ratio for one continuation is not the cost of building the entire system.

The series points to a practical order of questions. First define what counts as success. Then ask whether the model has a correct answer in its samples, whether a selector can find it, whether training changes reliability or coverage, and whether the written steps affect the answer. Only then compare the computational bill. A better score is useful; knowing which part of the pipeline produced it is more useful still.

## Limits

The technical-report figures are self-reported, from the specific versions linked above; they are not independent replications. Qwen's AIME sets are small and repeated samples are not independent questions. GPU-hours alone omit hardware details, utilization, and costs not itemized in the table; the two continuations are not the complete training pipelines. The DeepSeek and Llama reports describe different models, datasets, and procedures, so their numbers are not a controlled comparison. The local experiments elsewhere in this series use small models or synthetic tasks on a 32-core CPU with no GPU; their values cannot be generalized to frontier systems. The code here recomputes disclosed numbers rather than training a model or measuring GPU time.
