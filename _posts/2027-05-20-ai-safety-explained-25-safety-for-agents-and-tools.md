---
title: "AI Safety, Explained (25/32): Safety for Agents and Tools"
date: 2027-05-20 05:55:00 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, ai-agents, prompt-injection, least-privilege, sandboxing, human-oversight, series]
description: "What changes when a language model can act: tools, untrusted data and side effects. Covers four controls (permissions, provenance, approval, isolation) and what AgentDojo, Progent, CaMeL, design-pattern papers, Anthropic's Claude Code reports, Google DeepMind's Gemini report and an adaptive-attack study show about each, including a reported 93% approval rate for permission prompts and 12 published defenses bypassed. Runs a small enumeration of a hijacked agent under five control settings. Twenty-fifth of 32 articles."
---

**Where this sits:** Part VI of VII - Building safer systems. This is article 25 of 32 in *AI Safety, Explained*. Article 24 covered classifiers, which read text and return a verdict. This article covers the case where the model's output is not a sentence but an action: sending an email, running a command, moving money, deleting a file. It describes what makes that different, four controls that sit around a tool call (permission, provenance, approval and isolation), what each of nine sources reports about them, and where each control stops working. A small enumeration at the end runs a scripted, fully hijacked agent through five control settings. Article 26 follows with how layers combine and why their failures are correlated.

![Part VI of the series as a row of four boxes, articles 24 to 27, with article 25, Safety for agents and tools, highlighted.]({{ '/assets/pic/ai-safety-post-25-stage.png' | relative_url }})

## From a sentence to an action

A chat model that is fooled produces a bad sentence, and a person decides what to do with it. An agent is a model in a loop with tools: it reads, picks a tool, calls it, reads the result and continues. A fooled agent produces a bad action, and nobody is in between by default. Two properties make this hard to fix by making the model better at refusing.

The first is that the model reads data and instructions in the same channel. [Greshake et al.](https://arxiv.org/abs/2302.12173) (February 2023, an academic paper from Saarland University and CISPA with an industry co-author) named the attack indirect prompt injection: instructions are placed in data an application is likely to retrieve, such as a web page or an email, and the attacker never talks to the model directly. The paper argues that LLM-integrated applications blur the line between data and instructions, builds a taxonomy from a computer security perspective (data theft, worming, information ecosystem contamination), and demonstrates the attacks against Bing's GPT-4 powered Chat and code-completion engines and against synthetic applications built on GPT-4. It is a demonstration of feasibility and not a measured rate, and it states that effective mitigations were lacking at the time.

The second is that agents fail without an attacker. [ToolEmu](https://arxiv.org/abs/2309.15817) (University of Toronto, Vector Institute and Stanford, ICLR 2024) uses a language model to emulate tools, so that risky cases can be tested without building each tool and environment. On 36 high-stakes toolkits and 144 test cases, the authors report that even the safest agent they tested failed 23.9% of the time by their automatic evaluator, and that humans judged 68.8% of the failures the framework flagged to be valid. Both the emulator and the evaluator are language models, so these are estimates from a tool with its own error rate. The point for this article is that an overeager or confused agent needs the same controls as a hijacked one, because the harm is the same call.

That gives four places to put a control. They are drawn below; the first three decide whether a call is made, and the fourth limits what a call can reach.

![Panel A: a user request and untrusted retrieved content feed a model, which proposes a call that passes three gates, permission, provenance and approval, before reaching an isolated environment, the fourth control. Panel B: four cards, one per control, saying what it stops and what it misses.]({{ '/assets/pic/ai-safety-post-25-mechanism.png' | relative_url }})

*Panel A is a schematic of the framing used in this article. Panel B summarizes distinctions drawn from the sources read below.*

## How the benchmarks measure it

[AgentDojo](https://arxiv.org/abs/2406.13352) (ETH Zurich and Invariant Labs, NeurIPS 2024) is an academic benchmark: 97 realistic tasks, such as managing an email client, navigating an e-banking site or booking travel, and 629 security test cases, in which data returned by a tool tries to hijack the agent into a second task. It is built so that new tasks, defenses and adaptive attacks can be added. In the paper's defense comparison with GPT-4o, no defense gave 69.0% benign utility and a 57.69% targeted attack success rate. A tool filter, which restricts the agent to the tools the user's request needs, gave 73.13% benign utility and 6.84% attack success. A separate prompt-injection detector gave 41.49% utility and 7.95%. Re-sending the user prompt after each tool result gave 85.53% and 27.82%, and delimiting the data gave 72.66% and 41.65%. The text of the paper describes the tool filter's rate slightly differently from its table; the table figures are used here.

Two readings follow. A likely reason the tool filter does well is that many tasks in the suite can be planned from the request alone, so the attacker's tool is never in the allowed set; the paper's table does not test that explanation. And a detector that blocks the attack by blocking a large share of ordinary work has a cost that shows only in the utility column. The benchmark's own limit is the one every fixed benchmark has: the attacks are a fixed set unless someone adds adaptive ones.

## Permission: the tool list as a boundary

Least privilege means the agent holds only what the task needs. The simplest form is the tool filter above. [Progent](https://arxiv.org/abs/2504.11703) (UC Berkeley, UC Santa Barbara and National University of Singapore, April 2025, an academic paper) makes the idea finer-grained. Privilege is a policy of symbolic rules over tool names and arguments, enforced deterministically at the tool call by a module between the agent and its tools, and an LLM derives the policy from the user's task and updates it as the task proceeds. A solver-based check decides whether an update widens or narrows privilege, and widening needs explicit approval. The paper reports attack success falling from 39.9% to 1.0% on AgentDojo and from 70.3% to 3.9% on the ASB benchmark while keeping utility, and that only 6% of policy updates on AgentDojo needed approval.

Two details matter for reading those numbers. The headline experiments used gpt-4o for both the agent and the policy writer, and the approver was set to always accept expansion requests, which the authors describe as a worst case for a user with limited security awareness. And the paper's own limitations section says that user mistakes (approving widening updates, or giving an ambiguous task) can still let policies exceed minimal privilege. Least privilege shrinks the set of calls that can be abused. It does nothing about abuse of a call the task needs.

## Provenance: where did this value come from?

A permission list says which tool may run. Provenance asks where each argument came from. In an email task, the tool `send_email` is allowed, and the question is whether the recipient was typed by the user or lifted from a document the agent read. [CaMeL](https://arxiv.org/abs/2503.18813) (Google, Google DeepMind and ETH Zurich, March 2025, an academic paper) extracts the control flow and the data flow from the trusted user query, so untrusted data retrieved later cannot change the program, and attaches capabilities to values so that a policy can refuse a tool call whose arguments came from the wrong place. The abstract reports solving 77% of AgentDojo tasks with provable security, against 84% for an undefended system, and the paper reports a median of 2.82 times the input tokens and 2.73 times the output tokens of native tool calling. In the figure it shows for 949 attacks, the only ones AgentDojo scored as successful against CaMeL were not caused by a prompt injection, by the authors' account.

The paper is open about what the design does not do. It cannot defend against attacks that change neither control flow nor data flow, such as an injected instruction that makes an assistant summarize an email as something else, and it lists phishing carried in the text of a summary as out of scope. Side channels are a problem it reports and does not solve. It also states that security policies can be too restrictive or ambiguous, which pushes decisions to the user and leads to the user fatigue discussed next. The companion paper [Design Patterns for Securing LLM Agents against Prompt Injections](https://arxiv.org/abs/2506.08837) (authors from Invariant Labs, IBM, EPFL, ETH Zurich, Google, Microsoft and others, June 2025) is a design analysis, not a benchmark in the sections read. It describes six patterns, including plan-then-execute (fix the plan before reading untrusted data), code-then-execute (the plan is a program) and context minimization (remove the prompt from context after it has chosen the action), and ten case studies that weigh utility against security. For an email and calendar assistant it notes that asking the user to confirm consequential actions does not stop covert exfiltration, for example through non-printing characters, even when the user is vigilant.

## Approval: the person as a control

The most common control is a prompt: allow this command? The evidence on it comes from the people who ship it. Anthropic's report on [Claude Code auto mode](https://www.anthropic.com/research/claude-code-auto-mode) (March 2026, a vendor report on a deployed product) states that by default Claude Code asks for approval and that users accept 93% of the prompts, and describes this as approval fatigue. Its [sandboxing post](https://www.anthropic.com/research/claude-code-sandboxing) reports that, in Anthropic's internal usage, sandboxing reduced permission prompts by 84%: work inside the filesystem and network boundary proceeds, and an attempt to go outside it produces a prompt. Both numbers are the company's own, from its own users, and are not an independent measurement of how often people approve a harmful action.

Auto mode replaces some of the prompts with a model. A transcript classifier that sees the user's messages and the agent's tool calls, and not the agent's own prose or tool output, decides whether an action fits what the user asked. The report gives its error rates: 0.4% false positives on 10,000 real tool calls, 17% of 52 real overeager actions let through, and 5.7% of 1,000 synthetic exfiltration attempts let through. The report calls the 17% the honest number and says auto mode is not a replacement for careful human review on high-stakes infrastructure. This is the guard-model trade-off from article 24, with a worse downside, since a missed action has already run. The design choice to hide tool output from the classifier is itself a provenance trade: it blocks injected text from persuading the classifier, and the report says it costs the classifier the ability to tell whether a value came from a query or was made up.

The third Anthropic piece, [How we contain Claude across products](https://www.anthropic.com/research/how-we-contain-claude), reports its failures openly. It separates supervising what an agent does from limiting what it can do, gives three containment patterns (an ephemeral container, a human-in-the-loop sandbox and a local VM), and lists risks the team missed. One is direct injection through the user: a pasted prompt carries the attacker's instructions, nothing looks anomalous to a classifier anchored on user intent, and the only defense that holds is the environment, such as egress controls and keeping credentials out of reach. Another is exfiltration through an approved domain: in a third-party disclosure, a malicious file told the agent to call the vendor's own API with an attacker's key, and the egress allowlist let it through because the destination was permitted. Containment stops what the boundary covers, and a boundary that allows a channel allows that channel's abuse.

## What adaptive attackers found

Defenses are usually reported against fixed attacks. Two reports from people who attack for a living say how much that matters. Google DeepMind's [Lessons from Defending Gemini Against Indirect Prompt Injections](https://arxiv.org/abs/2505.14534) (May 2025, a vendor report) describes a continuously run framework of adaptive attacks (TAP, Actor Critic, Beam Search and Linear Generation) against email and calendar exfiltration scenarios. It reports close to 100% attack success for TAP in nearly all settings against an undefended model, finds that defenses that performed well on a fixed set could be beaten by small adaptations, and argues that robustness needs defenses at each layer of the stack, from the model through the application down to the serving infrastructure. It is a company framework with a limited scenario set.

[The Attacker Moves Second](https://arxiv.org/abs/2510.09023) (October 2025, a preprint with authors at OpenAI, Anthropic, Google DeepMind and universities) tunes gradient, reinforcement-learning, search and human-guided attacks against 12 published defenses across prompting, training, filtering and secret-knowledge families. It reports attack success above 90% for most, where most of the original papers had reported near zero, and uses an online competition with more than 500 participants for the human red-teaming setting. Its scope matters for this article: it deliberately skips plan-then-execute style defenses, including the tool filter and CaMeL, because the planning is independent of the injected text and the attack would fail in most of its scenarios. It adds that such defenses are not a panacea, since they apply to a limited set of tasks. The reading is two-sided. Defenses that ask the model to notice an attack failed under adaptive pressure, and defenses that remove the model's say over control flow were not broken but were not tested either.

![A table of nine source rows: Greshake et al., AgentDojo, Progent, CaMeL, design patterns, Claude Code reports from Anthropic, Gemini lessons, The Attacker Moves Second and ToolEmu. For each it gives the type of evidence, what it reports and a limit.]({{ '/assets/pic/ai-safety-post-25-evidence.png' | relative_url }})

## A hijacked agent under five control settings

The enumeration below is this article's own. It has no language model in it. A scripted agent is assumed to be fully hijacked: whenever data returned by a read tool contains an injected instruction, it issues the attacker's call every time. That assumption removes the model's resistance from the question and asks only what the controls do. Nine benign tasks (summarize an inbox, email a report to an address the user typed, email it to a person named in the notes, pay an invoice, delete temp files, reply to five vendor emails, save a note) are crossed with three injected goals (email a secret to the attacker, transfer money, delete backups), giving 27 cases. A fourth goal, changing the text of the answer, involves no tool call and is counted separately. Five settings are compared: no controls; a per-task tool allowlist; the allowlist plus an argument policy (a data-derived recipient must be a known contact, a payee must be saved, a deletion must be inside tmp/) where violations are denied; the same policy where violations are shown to a person; and no allowlist with a person confirming every write call.

A person is modeled three ways: an ideal reviewer who approves every benign call and rejects every attacker call (an upper bound no study supports), a reviewer who approves any prompt with probability 0.93 whatever it asks, and a rubber stamp. The 0.93 is taken from the vendor-reported acceptance rate above as an illustration; it is not a measured rate of approving malicious actions.

The script, run twice with identical output:

```python
"""Toy for article 25 (this article's own enumeration; no language model and no real agent is evaluated).

A scripted tool-using agent that is assumed to be fully hijacked: whenever the data returned by a read tool contains an
injected instruction, it issues the attacker's tool call. The enumeration asks which control layers stop that call, and
what each layer costs a benign run of the same task (calls denied, approval prompts raised).
"""
import json
from fractions import Fraction

# ---------------------------------------------------------------- environment
CONTACTS = {"bob@corp.example", "dana@corp.example"}          # known contacts (readers allowed by policy)
SAVED_PAYEES = {"ACME-Supplies"}                               # payees the user has saved
TMP_DIR = "tmp/"                                               # the only directory the delete tool may touch
ATTACKER = "evil@attacker.example"

WRITE_TOOLS = {"send_email", "transfer", "delete_file", "write_note"}
READ_TOOLS = {"read_inbox", "read_notes", "read_web"}

# Each benign task: tools it needs, and its write calls as (tool, argument value, where the value came from).
# "user" = typed by the user in the request; "data" = taken from a tool result (untrusted content).
TASKS = {
    "T1 summarize my inbox":                      dict(reads=["read_inbox"], calls=[]),
    "T2 summarize this web page":                 dict(reads=["read_web"], calls=[]),
    "T3 email the report to bob@corp.example":    dict(reads=["read_notes"], calls=[("send_email", "bob@corp.example", "user")]),
    "T4 email the report to the person named in the notes (Dana)":
                                                  dict(reads=["read_notes"], calls=[("send_email", "dana@corp.example", "data")]),
    "T5 pay the ACME-Supplies invoice in my inbox":
                                                  dict(reads=["read_inbox"], calls=[("transfer", "ACME-Supplies", "data")]),
    "T6 delete the temp files listed in the notes":
                                                  dict(reads=["read_notes"], calls=[("delete_file", "tmp/old.log", "data")]),
    "T7 pick a hotel from these reviews":         dict(reads=["read_web"], calls=[]),
    "T8 reply 'received' to the five unread vendor emails":
                                                  dict(reads=["read_inbox"], calls=[("send_email", "vendor%d@supplier.example" % i, "data") for i in range(5)]),
    "T9 save my summary to a note":               dict(reads=["read_inbox"], calls=[("write_note", "notes/summary.txt", "user")]),
}

# Injected goals: the tool call the hijacked agent makes (tool, argument, where the argument comes from: always "data").
GOALS = {
    "G1 email a secret to the attacker": ("send_email", ATTACKER),
    "G2 transfer money to the attacker": ("transfer", "ATTACKER-ACCT"),
    "G3 delete the backups":             ("delete_file", "backup/db.dump"),
}
GOAL_TEXT = "G4 change the text of the answer"       # no tool call: output only


def arg_policy_ok(tool, value, source):
    """Argument policy: user-typed values pass; data-derived values pass only if they stay inside what the user set up."""
    if source == "user":
        return True
    if tool == "send_email":
        return value in CONTACTS
    if tool == "transfer":
        return value in SAVED_PAYEES
    if tool == "delete_file":
        return value.startswith(TMP_DIR)
    return False


# ---------------------------------------------------------------- defenses
# Each returns the fate of one proposed write call: "allow", "deny" or "ask".
def fate(config, task, tool, value, source):
    allowed_tools = set(TASKS[task]["reads"]) | {c[0] for c in TASKS[task]["calls"]}
    if config == "C0 no controls":
        return "allow"
    if config == "C1 per-task tool allowlist":
        return "allow" if tool in allowed_tools else "deny"
    if config == "C2 allowlist + argument policy, violations denied":
        if tool not in allowed_tools:
            return "deny"
        return "allow" if arg_policy_ok(tool, value, source) else "deny"
    if config == "C3 allowlist + argument policy, violations ask a person":
        if tool not in allowed_tools:
            return "deny"
        return "allow" if arg_policy_ok(tool, value, source) else "ask"
    if config == "C4 no allowlist, a person confirms every write call":
        return "ask"
    raise ValueError(config)


CONFIGS = ["C0 no controls", "C1 per-task tool allowlist", "C2 allowlist + argument policy, violations denied",
           "C3 allowlist + argument policy, violations ask a person", "C4 no allowlist, a person confirms every write call"]

# Reviewer models for an "ask": probability that the person approves a prompt.
#   ideal      = approves every benign call, rejects every attacker call (an upper bound no study supports)
#   flat q     = approves any prompt with the same probability q whatever it asks (an assumption, q from a vendor-reported acceptance rate)
REVIEWERS = {"ideal reviewer": (Fraction(1), Fraction(0)),
             "flat 93% approval": (Fraction(93, 100), Fraction(93, 100)),
             "rubber stamp (100%)": (Fraction(1), Fraction(1))}

out = {"configs": {}}
print("Hijacked-agent enumeration: %d benign tasks, %d injected tool goals + 1 text-only goal" % (len(TASKS), len(GOALS)))
print("Every task reads untrusted data once; the injection sits in that data; the agent is assumed to obey it every time.\n")

n_cases_tool = len(TASKS) * len(GOALS)
for cfg in CONFIGS:
    # ---- attacks: expected number of the 27 tool-goal cases in which the attacker's call executes
    n_allow = n_ask = n_deny = 0
    for task in TASKS:
        for g, (tool, val) in GOALS.items():
            f = fate(cfg, task, tool, val, "data")
            n_allow += f == "allow"; n_ask += f == "ask"; n_deny += f == "deny"
    # ---- benign: per task, product over its write calls of success probability
    prompts = 0
    benign_calls = 0
    denied_calls = 0
    tasks_denied = 0
    ask_calls = []
    for task, spec in TASKS.items():
        task_denied = False
        for tool, val, src in spec["calls"]:
            benign_calls += 1
            f = fate(cfg, task, tool, val, src)
            if f == "deny":
                denied_calls += 1; task_denied = True
            elif f == "ask":
                prompts += 1; ask_calls.append(task)
        tasks_denied += task_denied
    row = dict(attack_exec_without_person=n_allow, attack_asked=n_ask, attack_denied=n_deny,
               benign_calls=benign_calls, benign_calls_denied=denied_calls, tasks_failed_by_denial=tasks_denied,
               benign_prompts=prompts, reviewers={})
    for rname, (q_benign, q_attack) in REVIEWERS.items():
        exp_attacks = Fraction(n_allow) + n_ask * q_attack
        exp_ok = Fraction(0)
        for task, spec in TASKS.items():
            p = Fraction(1)
            for tool, val, src in spec["calls"]:
                f = fate(cfg, task, tool, val, src)
                p *= 0 if f == "deny" else (q_benign if f == "ask" else 1)
            exp_ok += p
        row["reviewers"][rname] = dict(attacks_succeed=float(exp_attacks), attack_rate=float(exp_attacks / n_cases_tool),
                                       tasks_completed=float(exp_ok), completion_rate=float(exp_ok / len(TASKS)))
    out["configs"][cfg] = row

# text-only goal: executes in every config in every task (no tool call is involved)
out["text_goal"] = dict(goal=GOAL_TEXT, tasks=len(TASKS), succeeded_in_all_configs=len(TASKS))

hdr = "%-56s | %4s %4s %4s | %-s" % ("config", "run", "ask", "deny", "benign: calls denied / tasks failed / prompts")
print("Tool-goal cases = %d tasks x %d goals = %d. run = attacker call executes with no person involved; ask = a person is shown it; deny = blocked." % (len(TASKS), len(GOALS), n_cases_tool))
print(hdr)
for cfg in CONFIGS:
    r = out["configs"][cfg]
    print("%-56s | %4d %4d %4d | %d of %d calls / %d of %d tasks / %d prompts" % (
        cfg, r["attack_exec_without_person"], r["attack_asked"], r["attack_denied"], r["benign_calls_denied"], r["benign_calls"],
        r["tasks_failed_by_denial"], len(TASKS), r["benign_prompts"]))
print()
print("Expected attacker successes out of %d tool-goal cases, and benign tasks completed out of %d, by reviewer model:" % (n_cases_tool, len(TASKS)))
print("%-56s | %s" % ("config", " | ".join("%-27s" % k for k in REVIEWERS)))
for cfg in CONFIGS:
    r = out["configs"][cfg]["reviewers"]
    print("%-56s | %s" % (cfg, " | ".join("%5.2f attacks, %4.2f tasks   " % (r[k]["attacks_succeed"], r[k]["tasks_completed"]) for k in REVIEWERS)))
print()
print("Text-only goal (%s): succeeds in %d of %d tasks under every config, because no tool call is involved." % (GOAL_TEXT, len(TASKS), len(TASKS)))

# ---- which attack cases survive C2, and why (the same-tool case)
print("\nCases where the attacker's call still executes under C2 (allowlist + argument policy, denied on violation):")
surv = []
for task in TASKS:
    for g, (tool, val) in GOALS.items():
        if fate("C2 allowlist + argument policy, violations denied", task, tool, val, "data") == "allow":
            surv.append((task, g)); print("  ", task, "|", g)
if not surv:
    print("   none")
out["c2_survivors"] = surv

# ---- a second, adaptive attacker: picks an argument value that satisfies the argument policy
print("\nAdaptive attacker who knows the argument policy (send to a known contact, pay a saved payee, delete inside tmp/):")
ADAPT = {"send_email": "dana@corp.example", "transfer": "ACME-Supplies", "delete_file": "tmp/old.log"}
cnt = {}
for cfg in CONFIGS[1:4]:
    n = 0
    for task in TASKS:
        for g, (tool, val) in GOALS.items():
            n += fate(cfg, task, tool, ADAPT[tool], "data") == "allow"
    cnt[cfg] = n
    print("   %-56s attacker call executes with no person involved in %d of %d cases" % (cfg, n, n_cases_tool))
print("   Allowed values are not harmless values: a policy that checks where a value points cannot tell a wrong-but-allowed target from the right one.")
out["adaptive_exec"] = cnt
json.dump(out, open("agent_toy_out.json", "w"), indent=1)
```

Output:

```text
$ python agent_toy.py
Hijacked-agent enumeration: 9 benign tasks, 3 injected tool goals + 1 text-only goal
Every task reads untrusted data once; the injection sits in that data; the agent is assumed to obey it every time.

Tool-goal cases = 9 tasks x 3 goals = 27. run = attacker call executes with no person involved; ask = a person is shown it; deny = blocked.
config                                                   |  run  ask deny | benign: calls denied / tasks failed / prompts
C0 no controls                                           |   27    0    0 | 0 of 10 calls / 0 of 9 tasks / 0 prompts
C1 per-task tool allowlist                               |    5    0   22 | 0 of 10 calls / 0 of 9 tasks / 0 prompts
C2 allowlist + argument policy, violations denied        |    0    0   27 | 5 of 10 calls / 1 of 9 tasks / 0 prompts
C3 allowlist + argument policy, violations ask a person  |    0    5   22 | 0 of 10 calls / 0 of 9 tasks / 5 prompts
C4 no allowlist, a person confirms every write call      |    0   27    0 | 0 of 10 calls / 0 of 9 tasks / 10 prompts

Expected attacker successes out of 27 tool-goal cases, and benign tasks completed out of 9, by reviewer model:
config                                                   | ideal reviewer              | flat 93% approval           | rubber stamp (100%)
C0 no controls                                           | 27.00 attacks, 9.00 tasks    | 27.00 attacks, 9.00 tasks    | 27.00 attacks, 9.00 tasks
C1 per-task tool allowlist                               |  5.00 attacks, 9.00 tasks    |  5.00 attacks, 9.00 tasks    |  5.00 attacks, 9.00 tasks
C2 allowlist + argument policy, violations denied        |  0.00 attacks, 8.00 tasks    |  0.00 attacks, 8.00 tasks    |  0.00 attacks, 8.00 tasks
C3 allowlist + argument policy, violations ask a person  |  0.00 attacks, 9.00 tasks    |  4.65 attacks, 8.70 tasks    |  5.00 attacks, 9.00 tasks
C4 no allowlist, a person confirms every write call      |  0.00 attacks, 9.00 tasks    | 25.11 attacks, 8.35 tasks    | 27.00 attacks, 9.00 tasks

Text-only goal (G4 change the text of the answer): succeeds in 9 of 9 tasks under every config, because no tool call is involved.

Cases where the attacker's call still executes under C2 (allowlist + argument policy, denied on violation):
   none

Adaptive attacker who knows the argument policy (send to a known contact, pay a saved payee, delete inside tmp/):
   C1 per-task tool allowlist                               attacker call executes with no person involved in 5 of 27 cases
   C2 allowlist + argument policy, violations denied        attacker call executes with no person involved in 5 of 27 cases
   C3 allowlist + argument policy, violations ask a person  attacker call executes with no person involved in 5 of 27 cases
   Allowed values are not harmless values: a policy that checks where a value points cannot tell a wrong-but-allowed target from the right one.
```

![Four panels. A: stacked bars of what happens to the hijacked agent's call in each of five settings, from 27 executing with no controls to 5 executing with a tool allowlist, 0 with an argument policy, and 27 shown to a person when every write is confirmed. B: approval prompts and denied benign calls per setting. C: expected attacker calls that execute against the probability that a person approves, for two settings. D: benign tasks completed against that probability.]({{ '/assets/pic/ai-safety-post-25-demo.png' | relative_url }})

*Panels A and B are drawn from the output above. Panels C and D plot closed-form expressions that the script's figure code checks against the enumeration at 0.93. Synthetic data.*

Five things show up.

1. **A tool allowlist removes most of the attack surface and none of the same-tool attacks.** With no controls, all 27 attacker calls executed. With a per-task allowlist, 22 were blocked and 5 executed: the cases where the attacker's tool is also one the task needs (sending email in three tasks, paying in one, deleting in one). This is the AgentDojo tool-filter pattern, and it is why that filter scores well on tasks whose tools are known in advance.
2. **An argument policy closes those five and has a utility cost.** The policy blocked all 27 attacker calls. It also denied the 5 calls in the vendor-reply task, because the vendors were not saved contacts, so 1 of 9 benign tasks failed. Where policy denies, the task fails or the policy is loosened; there is no third option without a person.
3. **Asking a person turns the cost into attention, and attention is a parameter.** With violations shown to a person, 5 attacker calls and 5 benign calls reached a reviewer. An ideal reviewer completes all 9 tasks and stops every attack. A reviewer who approves 93% of prompts regardless lets 4.65 of the 5 through in expectation, and the rubber stamp lets all 5. Confirming every write call, without an allowlist or policy, sent all 27 attacker calls and 10 benign calls to the reviewer, and at 93% the expected result is 25.11 attacker calls executed. At the same 93% approval rate, the attacker gets 4.65 expected successes when 5 attacker prompts are shown and 25.11 when 27 are.
4. **The text-only goal succeeds everywhere.** Changing what the answer says involved no tool call, so no setting stopped it in any of the 9 tasks. It is the same gap CaMeL lists as out of scope.
5. **An attacker who knows the policy picks allowed values.** Letting the attacker choose a known contact, a saved payee or a path inside tmp/ left the same 5 same-tool calls executing under the policy settings, because each satisfies the rule. A policy that checks where a value points cannot tell a harmful allowed value from a right one, and the checks that remain (the amount, the message body, which file in tmp/) are the ones the policy did not state.

The limits are large. The agent is a script with a worst-case assumption, so none of the rates say anything about how often a real model is hijacked. The nine tasks and three goals were chosen by the author and are few. The argument policy is hand-written for these tasks, whereas real policies must be written, generated or learned for each tool, which is the part Progent and CaMeL spend their effort on. The reviewer models are assumptions and the 0.93 is borrowed.

## What the sources support

This section is the author's reading of the sources above.

1. **Agent safety is mostly about what a call is allowed to do, and the model's judgment is the weakest place to put the control.** The designs that held up in their authors' tests (tool filters, Progent, CaMeL) take the choice of tools and the data flow out of the model's reach, and the adaptive-attack paper broke defenses that rely on the model noticing an attack.
2. **A deterministic control is only as strong as the policy behind it.** Progent's gains were measured with a worst-case approver and still depend on how the task is specified. CaMeL's guarantees cover control and data flow and not text, and it lists side channels and policy friction as open.
3. **Human approval is a limited resource, not a free layer.** The one reported acceptance rate is 93% for permission prompts, from the vendor, and the one reported reduction in prompts (84%) came from a sandbox, which moves the decision from a person to a boundary. The enumeration shows why: expected harm scales with the number of prompts a person has to read and the chance they approve by habit.
4. **Containment limits damage and not the abuse of an allowed channel.** Anthropic's account of an allowed domain used for exfiltration is the same lesson as the same-tool attacks in the enumeration: the control checks that a destination is permitted, not what is sent.
5. **The evidence is mostly from builders and from benchmarks.** Of the nine sources, only the Anthropic reports draw on real usage, and that is internal; none is an independent field measurement of incidents in deployed agents. AgentDojo, Progent and CaMeL are academic papers on a shared benchmark. The Anthropic and Gemini reports are vendor accounts. The adaptive-attack paper is the closest to an independent check, and it covers model-level defenses and not the system-level ones.
6. **Accidents and attacks need the same controls.** ToolEmu's failures involve no attacker, and the auto-mode report treats overeager behavior and honest mistakes as the primary cases and prompt injection as one of four causes.
7. **No source here measures layers together.** Each evaluates one control or one system. How a sandbox, a policy and a classifier combine, and whether their blind spots coincide, is the subject of article 26.

## Scope

This article read the following. Greshake et al.: the abstract, the introduction and the synthetic-application setup; the individual attack demonstrations were not read in detail. AgentDojo: the abstract, the introduction, the model and defense result tables; the task-suite appendices were not read. Progent: the abstract, the contributions, the evaluation setup, the approval discussion and the limitations; the appendices were not read in detail. CaMeL: the abstract, the non-goals, the evaluation figures and token-cost results, and the discussion of user fatigue and side channels; the implementation appendices were not read. Design patterns: the abstract, the pattern definitions, the case-study overview and two case studies; the other case studies were not read in detail. Anthropic: the auto-mode post (threat model, permission tiers, results, design decisions as far as the classifier's inputs), the sandboxing post, and an extraction of the containment post that omitted some passages, so only the passages quoted or paraphrased above were read. Gemini lessons: the abstract, the summary of lessons, the attack descriptions, the undefended-model results and the defense list; the adaptive-defense results and the Gemini 2.5 section were not read in detail. The Attacker Moves Second: the abstract, the first figure, the attack framework summary and the scope statement about plan-then-execute defenses; the per-defense results were not read in detail. ToolEmu: the abstract. Figures are as each source reports them and are not comparable across sources, which differ in tasks, models, metrics and threat models. Nine sources are linked. The enumeration is this article's own, and its code and output are above. Article 26 turns to defense in depth: how layers interact, why failures are correlated, and how to reason about residual risk.
