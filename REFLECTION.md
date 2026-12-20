# AI-EL Agentic Development Reflection

**Course:** CSS4007 Artificial Intelligence  
**Team:** Dinara Bergen and Symbat Toregaliyeva  
**Status:** Draft for both team members to review and personalize.

## 1. How we used an AI coding assistant

We used an AI coding assistant as a development and documentation helper. It helped inspect repository structure, propose implementation steps, draft code and tests, and organize evaluation and project documentation.

The work remained under student review. We checked generated changes against the repository, ran tests where possible, and kept important implementation and evaluation decisions in Git history and project notes.

## 2. Useful contributions

The assistant helped us:
- structure the FastAPI backend and its request/response models;
- develop and test retrieval behavior and source metadata handling;
- organize evaluation questions, protocols, and scoring reports;
- prepare documentation and explain system behavior;
- identify gaps between planned features and the actual implementation.

## 3. Mistakes and limitations

AI-generated code and explanations were not treated as automatically correct. In a retrieval-based safety information project, a valid source identifier does not guarantee that an answer fully addresses the question. Automated checks also cannot replace independent human review.

The Stage 5 comparison identified a trade-off: evidence coverage and refusal behavior improved, but median ordinary lookup time increased from 10.46 seconds to 16.09 seconds. Two Russian multi-source prompts still failed complete coverage. These results helped us keep limitations visible rather than presenting only successful cases.

## 4. How we verified the work

The repository records 50 backend tests and 2 Flutter widget tests passing, no static-analysis errors with two deprecation notices, successful Russian and Kazakh agent smoke tests, and manual verification of selected mobile integration and safety flows.

Before final submission, both team members should confirm the exact test commands, build, and environment used for these checks and add any additional verification evidence.

## 5. What we learned

We learned that AI-assisted development still needs clear requirements, small changes, reproducible tests, source review, and human judgment. The assistant can speed up routine work, but the team must understand the code, check the evidence, and make the final decisions.

## 6. Individual reflection to complete

**Dinara:** add a short paragraph describing which AI/backend/evaluation tasks you personally completed, one problem you encountered, how you checked the result, and what you learned.

**Symbat:** add a short paragraph describing which mobile/UI/integration tasks you personally completed, one problem you encountered, how you checked the result, and what you learned.

Do not submit this reflection unchanged until both students have added their own honest experience.
