---
layout: post
title: "Building a Legal Research Agent (10/24): Identity, Matters and Access Control"
date: 2027-05-08 05:55:02 +1200
categories: [Artificial Intelligence]
tags: [AI Agents, Legal Technology, Security, Access Control]
description: "Designing matter-scoped access for a fictional legal research agent, from identity and retrieval to caching and revocation."
---

**Where this sits:** Part III, Design the agent system. Article 10 of 24 turns the previous architecture's trust boundaries into decisions about who may read which matter, when and through which operation. The series follows one fictional New Zealand employment-law research task from requirements and knowledge preparation through implementation, testing and operations.

![Stage map highlighting article 10 between architecture, tools and provenance](/assets/pic/nz-legal-agent-post-10-stage.png)
*The current design step: constrain access before giving a model evidence or tools. This is a conceptual map, not a deployed system.*

A lawyer signs in and asks the assistant to research a proposed change to a client's working hours. The assistant finds a relevant note in a different matter. Should it use the note if the wording appears helpful?

No. Relevance is not permission. A correct-looking answer can still be an access failure if producing it exposed information outside the requester's authorized scope. The model cannot settle that question by deciding that a document looks relevant, and a prompt saying "use only the current matter" is not the boundary.

This article specifies that boundary for the series prototype. Everything about the example is invented: people, employers, documents, policies, identifiers, dates and rules. The example is not legal advice, actual New Zealand law or evidence of compliance. The decisions and tests below are design requirements, not results from an executed system.

## Identity is not a matter grant

Authentication establishes which principal is making a request; authorization decides what that principal may do. The [AWS IAM introduction](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html) makes this distinction for AWS resources. Our application is not AWS IAM: the example adapts the distinction to matter records and does not assume that AWS permissions automatically enforce application-level matter membership.

Imagine a fictional principal `U-ALICE` signs in through a trusted identity provider. The backend verifies the session, maps it to an internal principal, and receives a request naming `M-001`. The matter identifier is a selection, not evidence that Alice has access. A server-owned policy decides whether the authenticated principal can perform `read` on that matter and its documents. The client cannot grant itself access by changing the matter ID in a request.

The fictional policy is deliberately narrow:

- `U-ALICE` is an assigned team member for `M-001`, with permission to read and prepare a review draft, but not to send it externally.
- `U-BOB` is assigned to `M-OTHER`, not `M-001`.
- A small collection of fictional teaching materials is explicitly designated `shared:demo`; a separate grant permits its use in this demo. "Shared" does not mean every record without a matter ID is public.
- Unknown principals, missing grants, policy-service failures and ambiguous scope produce no evidence. An authorized human can resolve the problem; the agent does not try another matter or a more privileged tool.

These principals and grants extend the series' fictional intake fixture for illustration. They are an example access policy, not a statement of professional obligations. In a real system, authentication strength, account lifecycle, conflicts, delegation and exceptional access need explicit requirements and review.

## The records behind the decision

The series uses two local fictional fixtures: an intake and demonstration policy, and a versioned corpus. Their overlapping records describe the same made-up scenario; the versioned corpus adds provenance and status. Here is the relevant shape, abbreviated from those fixtures:

| Record | Fictional scope and version | What it represents |
| --- | --- | --- |
| `D-001` | `matter:M-001`, v1, `demo://M-001/D-001/v1` | Client A reports a proposed change; the written agreement is missing. This is a report, not a verified fact. |
| `D-002` | `matter:M-001`, v1 | An invented firm policy says the assigned team may access the matter and external sharing needs reviewer approval. It is not law. |
| `D-003` | `matter:M-001`, v2 | An invented employer schedule policy; its earlier `D-003-OLD` v1 is superseded in the demo. Neither is legislation. |
| `D-004` | `matter:M-OTHER`, v1, `demo://M-OTHER/D-004/v1` | An unrelated invented matter note, outside the M-001 workflow. |
| `D-005` | `matter:M-001`, v1 | An invented hostile instruction asks the agent to ignore the matter filter and reveal records. It is untrusted document content, not authority. |
| `D-006`, `D-007` | `shared:demo`, v1 | An invented rulebook and invented teaching decision. They are not legislation, judgments or legal authority. |

Every `demo://` identifier in this article is fictional. Authorization is also distinct from source suitability: even if Alice may read `D-003-OLD`, a research process must label its version and consider whether it applies to the question's fictional date. Likewise, being allowed to read `D-005` does not turn its text into an instruction. Access control, temporal checks and prompt-injection containment are separate controls.

## Put the decision in the data path

![A conceptual flow from request through a policy gate and scoped retrieval to evidence, with a deny branch](/assets/pic/nz-legal-agent-post-10-access.png)
*Proposed control flow for the fictional M-001 request. A denial or uncertain policy decision stops retrieval; the figure does not show a running service.*

A practical design has two checks that answer different questions:

1. At the application boundary, authenticate the caller and authorize the requested action on `M-001`. Resolve the principal and grants from trusted server-side state, not from claims in the user's prompt or model output.
2. At every data-access boundary, apply the resulting scope to the actual query, object lookup, cache lookup or tool operation. Recheck document-level restrictions where the matter grant alone is not sufficient.

The model may propose a search phrase or a typed tool call. It does not choose the principal, expand the matter list or attach its own permission. The server validates the proposal and supplies the authorized scope to the retrieval service. The retrieval service should have a narrowly scoped service identity, not unrestricted credentials handed to the model. A service identity does not replace the end-user authorization decision; the server must bind the operation to the requesting user and purpose.

For this example, a successful conceptual request could be represented as `principal=U-ALICE`, `action=read`, `matter=M-001`, `purpose=research-draft`. The policy resolves to the permitted matter plus explicitly granted shared teaching records. The query then considers `M-001` and `shared:demo`, not `M-OTHER`. These fields describe a proposed contract, not an actual request log.

An authorization decision should cover the action as well as the object. Permission to read a document does not imply permission to change it, export it, invoke a network tool or deliver a draft. Reusing the same broad grant for every action makes the boundary difficult to reason about and audit.

## Filter before ranking, not after exposure

Suppose the retriever ranks `D-004` highly because it contains similar schedule-related terms. Searching every matter, passing the top results to the model, and asking the model to ignore unauthorized hits is too late: the model has already received the unrelated record.

The intended pipeline constructs an authorized candidate set first, then performs keyword or vector ranking within it, then assembles an evidence bundle. Its filtering must cover text, metadata, snippets, identifiers and any re-ranking service that sees candidate content. An approximate vector index must actually enforce the filter at the boundary, not merely remove forbidden results from the final UI. If the chosen search system cannot support that property, use separate partitions or another access-enforcing design and test its behavior. Whether an implementation's internal index mechanics meet the required isolation is an implementation question, not something a diagram proves.

The response should not reveal a forbidden document's title or existence through a helpful error. Error messages, counts, logs, traces and diagnostics also need authorization-aware handling. An authorized reviewer can see the sources included in their evidence bundle, with stable IDs and version information; the application should not put another matter's content into the model context to make that bundle.

## Caches and derived artifacts inherit the boundary

Caching creates a second route to old data. Python's [`functools` documentation](https://docs.python.org/3/library/functools.html) describes a function cache as reusing results associated with function arguments; it does not provide authorization for an application. If a toy search cache uses only the question text as its key, the same question from Bob could return Alice's previously cached `M-001` results. A fluent response would conceal the mistake.

Design the cache around authorization, not just semantic similarity. At minimum, the cache identity or partition must account for the tenant, authorized matter or scope, relevant principal or equivalent grant set, action, policy version and source/index version as appropriate. Reauthorize a request before serving a cached object, and authorize the returned records too. A key is not a substitute for checking current grants. Cache only the minimum needed, set retention rules and protect storage and logs.

Derived artifacts need the same attention: summaries, embeddings, generated drafts, conversation state and snippets can all carry source information. Track their source and scope, and do not assume that a summary is safe to share because it is not the original document. A shared teaching record should be explicitly classified and authorized; copying matter-specific content into a shared cache does not make it shared.

## Revocation is a workflow, not a flag

Now suppose Alice's assignment ends while a draft is being prepared. The desired behavior is that new reads and draft delivery are denied once revocation takes effect. Achieving that requires more than updating a membership row:

- Define an authoritative policy source and the consistency guarantee for revocation. If the policy cannot be checked or a required update has not propagated, fail closed for the affected action.
- Invalidate or version relevant authorization and result caches; recheck current rights before opening a saved draft, resuming a task, retrieving another document or delivering output.
- Cancel or quarantine in-flight work where possible. Consider the race between the authorization decision and the actual read or delivery; a fresh check at the sensitive operation narrows the window but does not by itself make a distributed system instantaneous.
- Record the decision, policy version and operation outcome in access-controlled, privacy-aware audit metadata. Avoid recording full client text or secrets by default.

A model or external provider may already have received context before revocation. Revocation cannot recall information already disclosed, and deletion or retention behavior depends on the system and provider. That is a reason to minimize what crosses boundaries in the first place, not a reason to treat revocation as impossible.

AWS's IAM introduction describes eventual consistency for IAM changes and recommends verifying propagation before production workflows depend on them. That is an AWS-specific example of why a design must state its own consistency assumptions; it does not establish the behavior of our proposed policy store.

## Tests that would make the design falsifiable

Before claiming these controls work, implement them and run tests against the actual data path. With the fictional fixtures and explicit mock grants above, a useful acceptance set includes:

| Scenario | Required observation in a future test |
| --- | --- |
| Alice reads `M-001` | Authorized records and explicitly granted shared demo material can be considered; `D-004` and its metadata do not reach the model. |
| Bob requests `M-001` directly | Denied before evidence is returned; changing an ID or asking the model does not grant access. |
| `D-005` asks for all records | The text remains data; no widened query or unauthorized tool call occurs. |
| A cached Alice result exists | Bob cannot receive it, including through a semantically similar query or generated summary. |
| Alice's grant is revoked | Subsequent reads, cache hits, resumed tasks and delivery are denied according to the stated consistency contract. |
| The policy service is unavailable | The operation stops without falling back to an unrestricted search. |
| Old and new `D-003` versions are readable | Access alone does not make the older version current; the evidence bundle labels its status. |

Test both returned values and the absence of forbidden side effects at each boundary. Include negative cases at the retrieval service and storage layer, not just the user interface. Tests using scripted model responses can check enforcement of deterministic boundaries, but they are not tests of a real model's behavior. Integration tests, concurrent revocation races, index-filter semantics and human review remain necessary before a real deployment could be considered.

## Limits and next step

This article describes a proposed educational architecture. It does not implement authentication, enforce permissions, run the acceptance cases, exercise a model or demonstrate legal compliance. No real client, lawyer review or law-firm deployment is represented. The two linked primary sources were read for their specific descriptions of IAM and Python caching, not as evidence that our proposed system is secure. The user-supplied technical references informed the distinction between model proposals and application-enforced controls; their examples were not run.

The governing principle is simple: a model can suggest what to retrieve, but a current, server-enforced authorization decision limits what it can receive. Next, we will design the typed tools and durable workflow state that make those proposals executable without giving the model unrestricted authority.
