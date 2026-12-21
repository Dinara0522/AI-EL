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

## 6. Shared reflection on the development process

This project required us to move beyond the tools and methods we had already used in our Mathematics and Statistics studies. We were familiar with structured problem solving and working with evidence, but building a mobile application connected to a backend and a local AI model introduced a new set of practical engineering tasks. We had to learn how the application, API, database, retrieval components, model server, and evaluation scripts interacted.

The local setup was one of the most demanding parts of the work. A successful backend start did not automatically mean that the local model or the mobile application was connected correctly. The environment required compatible model files, dependencies, ports, and configuration. The repository also records a Windows-specific ONNX Runtime import issue, which led us to isolate and pin the semantic-search dependencies. This taught us to separate installation problems from application logic and to verify each component independently before testing the integrated flow.

We also learned that improving an AI assistant is not simply a matter of making its answers sound more natural. Our evaluation exposed missing evidence, incomplete citations, incorrect refusals, and urgent-source routing issues. We used these failures to guide further changes and then compared the earlier and updated agent on a new fixed set of questions. The updated agent improved evidence coverage and refusal checks, but ordinary lookup became slower and two Russian multi-source questions still resulted in abstention. We kept those outcomes in the report because a meaningful evaluation must include weaknesses as well as improvements.

Another important lesson was how to interpret evaluation results responsibly. We learned to distinguish retrieval relevance, evidence coverage, citation correctness, factual correctness, language match, safe abstention, and tool selection. We also learned not to combine different test sets or present automated checks as proof of general accuracy. The two-rater review gave us a more structured way to examine the assistant's responses, while also showing that a small synthetic sample cannot establish real-world reliability.

The project strengthened our ability to learn unfamiliar technical systems, investigate failures, coordinate work across mobile and backend components, and explain what our evidence supports. We did not begin as specialists in mobile engineering or local language-model deployment; we developed these skills while building and testing the prototype. Our main achievement was not only assembling the application, but understanding its boundaries, measuring its behavior, and documenting the remaining limitations.

## 7. Individual reflections

### Dinara Bergen — AI, backend, and evaluation

My main area of responsibility was the AI and backend side of AI-EL. I worked on the backend structure and retrieval workflow, the curated knowledge-base handling, the agent tool workflow, and the evidence checks that help keep answers connected to the available sources. I also worked on the evaluation process: preparing and organizing test questions, comparing system behavior across evaluation stages, reviewing failures, and documenting what the metrics actually show.

One of the most challenging parts was getting the local AI environment to work as a complete system. The backend, local model server, model files, dependencies, and mobile client each had their own configuration requirements. I learned that a service starting successfully does not prove that the complete AI workflow is functioning. I had to understand the roles of the separate components, check their configuration, and use targeted tests and evaluation outputs to locate problems. Another important challenge was making the agent handle unsupported questions safely and provide evidence for its answers. The evaluation showed that retrieval and citation quality need to be checked separately, and that an assistant should abstain rather than fill gaps with unsupported information.

Coming from a Mathematics and Statistics major, I was more familiar with analytical reasoning and interpreting results than with deploying a local language model or integrating a multi-component software system. This project pushed me to learn those engineering concepts in practice. I became more careful about experimental design, denominators, comparisons, and the difference between an automated check and a human judgment. I learned not to report only the best results: the remaining Russian multi-source failures and the increase in ordinary lookup time are also important findings.

### Symbat Toregaliyeva — mobile application and integration

My main area of responsibility was the Flutter mobile application and its integration with the backend. I worked on the user-facing application structure, navigation and bilingual interface, and the safety-related screens and flows, including emergency information, the SOS confirmation interface, and trusted-contact functionality. I also worked on connecting the mobile application to the backend so that the user interface could communicate with the AI service.

A major challenge was running and checking the complete application rather than looking at the mobile interface in isolation. The Flutter application, backend API, and local AI service had to be running with compatible settings, and the mobile client had to reach the backend through the correct address for the development environment. This made debugging more complicated: an issue visible in the app could come from the mobile code, backend availability, network configuration, or the local model service. I learned to check the components separately and then verify the integrated flow. The project records manual checks of mobile AI integration, emergency routing, and the SOS confirmation dialog, alongside Flutter widget tests.

As a Mathematics and Statistics student, I had to learn practical mobile-development and integration concepts that were outside my usual coursework. Working through these tasks helped me understand how interface decisions, API behavior, and backend availability affect the user's experience. It also reinforced the importance of communicating safety boundaries clearly: the app presents emergency information and requires an explicit user action; it does not automatically place emergency calls or send messages.

### Shared learning

We both learned that building an AI-enabled application involves much more than connecting a model to a chat screen. It requires understanding the data, retrieval behavior, software integration, failure modes, evaluation criteria, and the limits of the claims made about the system. We used our analytical background to approach unfamiliar technical problems systematically, learned new tools while implementing the project, and improved our ability to explain and evaluate the resulting system. The project was demanding, but it gave us practical experience in applying AI concepts and evidence-based reasoning to a real software prototype.
