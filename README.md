# Explainable Grading Interface

This repository provides supplementary materials for a study investigating how explanation decomposition and inline evidence highlighting support human decision-making in AI-assisted grading.

The study adopts a design-oriented perspective: understanding the proposed approach requires examining how grading criteria, AI recommendations, explanations, and supporting evidence are presented together. This repository documents the interface and its development through high-resolution figures, design-session materials, tutorial videos, and source code. It also provides the qualitative codebook and code-prevalence tables to support transparency in reporting the qualitative analysis.

## Interface Overview

The interface supports the assessment of short student arguments from an Instructional Psychology course. Users inspect a student's response alongside AI-generated grading recommendations and explanations, consult supporting information, and make their own scoring decisions.

The design connects explanations to specific grading criteria, allowing users to examine the basis for each recommendation. Depending on the experimental condition, relevant passages are additionally highlighted within the student's response.

![Overview of the explainable grading interface](Design.png)

*Figure 1. Design of the explainable grading interface.*

## Three Experimental Conditions

The study compared three interface versions to examine the contributions of explanation decomposition and inline highlighting.

| Feature | V1: Combined rubrics | V2: Decomposed rubrics | V3: Decomposed rubrics with highlights |
| --- | --- | --- | --- |
| Assessment structure | Three rubrics combining multiple requirements | Six sub-rubrics separating the original requirements into smaller assessment units | Same six sub-rubrics as V2 |
| Explanation format | Natural-language explanations for each combined rubric | Natural-language explanations for each sub-rubric | Natural-language explanations for each sub-rubric, accompanied by inline highlights |
| Inline evidence highlighting | Absent | Absent | Present |
| Score per rubric or sub-rubric | 0 or 1 | 0 or 0.5 | 0 or 0.5 |
| Maximum score per argument | 3 | 3 | 3 |

Here, **rubric** refers to an original exam criterion that combines multiple requirements. A **sub-rubric** is a smaller assessment unit produced by decomposing an original rubric; it may still contain more than one closely related requirement.

![Comparison of the experimental interface versions](UI_Versions.png)

*Figure 2. Interface examples illustrating the experimental conditions.*

### Explanation Decomposition

V1 presents explanations at the level of the original combined rubrics. V2 and V3 divide these into smaller assessment units, each with its own explanation and scoring decision.

This comparison examines whether aligning explanations with smaller decisions helps users verify recommendations and identify which requirement is satisfied or violated.

### Inline Evidence Highlighting

V3 adds highlights within the student's response to connect explanations with relevant textual evidence. The highlights are intended to help users locate and inspect the passages underlying an assessment.

Comparing V2 and V3 allows the contribution of highlighting to be examined while retaining the same decomposed assessment structure.

### Uncertainty Communication

The study also included cases where the AI expressed uncertainty about a grading recommendation. These cases allowed us to examine how users interpreted uncertainty and whether they accepted, verified, or overrode the recommendation.

## User Study

The evaluation involved 66 participants, with 22 assigned to each interface version. Each participant graded three student arguments using their assigned interface.

The study examined grading accuracy, task completion time, perceived task load, and reliance on AI recommendations. Participants' written justifications provided additional insight into how they interpreted explanations, verified evidence, and made scoring decisions.

The instructional materials used to introduce the task and interface are available in the [Tutorial Videos folder](Tutorial%20Videos/).

## Iterative Design Process

The interface was developed through an iterative design process involving co-design and follow-up interviews. The materials below document earlier versions of the interface and provide context for the development of the evaluated design.

- [Design-sessions documentation](Design%20Sessions/Design%20Sessions.pdf)
- [Mockup used during co-design](Design%20Sessions/CoDesign_Mockup.png)
- [Mockup used during interviews](Design%20Sessions/Interview_Mockup.png)

These earlier mockups represent stages of the design process and should be distinguished from the experimental conditions described above.

## Qualitative Analysis

The repository includes two complementary appendices:

- [Qualitative codebook](Appendix_Qualitative_Codebook.md): code definitions and illustrative examples used to analyse participants' written responses.
- [Code-prevalence tables](Appendix_TA_Code_Prevalence.md): the distribution of codes across the analysed responses and experimental conditions.

These materials provide additional detail beyond the qualitative findings reported in the paper.

## Source Code

The [code folder](code/) contains the grading interface implementation, including the Flask application, HTML templates, static assets, and database-related scripts.

The code accompanies the research interface and provides implementation details for readers interested in inspecting or adapting the study materials.
