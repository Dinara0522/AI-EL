# AI-EL Final Submission Checklist

**Working branch:** `final-development`  
**Current documented application status:** mobile integration and selected checks recorded as complete in the root README.

## Already documented in the repository

- [x] Flutter mobile app and backend integration commits are present.
- [x] Root README records 50 backend tests and 2 Flutter widget tests passed.
- [x] Root README records no static-analysis errors and two deprecation notices.
- [x] Root README records Russian and Kazakh agent smoke tests passed.
- [x] Root README records manual verification of mobile AI integration and emergency routing.
- [x] Root README records the SOS confirmation dialog tested successfully.
- [x] Stage 4 and Stage 5 automatic evaluation artifacts are stored in `evaluation/`.
- [x] Stage 5 comparison and independent-rater rubric are stored.
- [x] Human-evaluation worksheet link is documented.

## Dinara's documentation and AI/evaluation tasks

- [ ] Review the updated report with Symbat and confirm that the team contribution summary is accurate.
- [ ] Complete human evaluation with two independent raters using the prepared worksheet and rubric.
- [ ] Review disagreements and calculate exact scores and agreement/consensus only after both raters finish.
- [ ] Add the final evaluation summary to the report and evaluation README.
- [ ] Review Stage 5 latency regression and document a profiling explanation only if measured.
- [ ] Keep Stage 5 Russian multi-source failures visible in the limitations section.
- [ ] Review GOV.KZ and Adilet links and legal wording before the defense.
- [ ] Confirm that the AI demo uses the final integrated app and the exact backend/model setup described in README.
- [ ] Add a sanitized agent log/reflection for later agent-assisted documentation work if the course requires a complete agentic-development reflection.

## Shared team tasks

- [ ] Both teammates review the final report and approve the contribution section.
- [ ] Capture 3 to 5 screenshots from the final tested application: home screen, Kazakh chat, Russian chat, cited answer, and SOS confirmation.
- [ ] Run a clean-checkout setup test and record the exact environment and commit.
- [ ] Confirm all test commands and outputs that will be shown during the presentation.
- [ ] Rehearse the live demo: supported lookup, citation display, unsupported question, language switch, and urgent-information path.
- [ ] Prepare a fallback recording or verified screenshots in case the live environment fails.
- [ ] Check that no API keys, local model binaries, databases, personal data, or temporary SDK files are committed.
- [ ] Confirm the correct branch and commit that will be submitted to the instructor.
- [ ] Confirm the submission procedure and submit the repository link in the required course location.

## Important reporting rules

- Do not describe the prototype as a production emergency service.
- Do not claim that the app calls emergency services or sends messages automatically.
- Do not describe automated Stage 5 checks as human factual accuracy.
- Do not claim that human evaluation is complete until two raters finish.
- Do not hide the Stage 5 ordinary lookup latency regression.
- Do not claim that every safety or mobile flow works unless it is shown in the final tested build.
- Keep Stage 4 and Stage 5 metrics separate because their datasets and denominators differ.

## Repository branch warning

The repository currently has separate `main` and `final-development` branches. The current implementation and updated documentation are on `final-development`, while `main` still has the older planning-stage README. Before submission, the team must agree which branch is the final submission branch and ensure the instructor receives the correct branch URL. Do not merge or force-push branches without checking all commits first.
