The goal of this assignment is for you to take on a high-risk project that you always wanted to try but were afraid to fail. Here you can fail in your aim and still achieve a high score on your assignment. Grading will be based on your level of effort, not how great your results were. For this reason, we encourage you not to choose something that will be an easy task for you. Even if you will fail miserably in the end and produce no result or bad results, as long you have tried hard, you can still get a high score on this assignment. 

## Learning Outcomes

- Design a project related to AI in healthcare.
- Use various technologies and methods to create an approach to solving a healthcare question. 
- Write an ACM-style research report. 
- Present the findings of your project in a recorded presentation. 

## Forming Teams

This assignment can be done individually or in collaboration with peers from your course. We invite you to post in Ed Discussion about your interests to connect with other people in the course. Teams can consist of a maximum of 3 people—note, the scope and quality of work should align with the size of your team. Teams must be formed and finalized at least 2 weeks before the assignment is due. 

## Potential Topics

The topic you choose will have the most impact on the eventual design and shape of your project. Think carefully about where your interests lie, what will be possible in the time you have this semester, and what the combined interests and skills of your potential group members are when deciding on a topic.  

The most important goal of this project is to try to come out of your comfort zone to explore something new. Do not be afraid of failing. Failing is the part of learning process. Nowadays, new knowledge has been acquired through being curious and having the audacity to try.  

Some example topics include: 

- Building an AI method for health risk prediction.
- Using LLM models to solve health issues.
- Implementing explainable AI methods in healthcare. Read about [Su-In Lee's lab](https://aims.cs.washington.edu/su-in-lee) for more. She and her team research using explainable AI in healthcare.
Creating a tool to analyze clinical notes.
Writing a report related to social sides of AI in Health (such as ethical, legal, and fairness of AI in health). [Here is an example](https://arxiv.org/pdf/2305.14930.pdf).

If you like to work on LLM related topics. Here is the [summary I wrote](NIPSSummary-1.txt) about the content I learned from NeurIPS2023 in New Orleans, which might be able to provide some ideas for your high-risk project.

### Project Ideas from Professor

- Alzheimer’s disease: Using DementiaBank speech data, students would develop speech/language models and RL-based adaptive question selection to estimate cognitive status from shorter answers and fewer questions. The project may later incorporate MRI/PET from ADNI to predict amyloid and tau burden; data: [DementiaBank](https://talkbank.org/dementia/access/) and [ADNI](https://adni.loni.usc.edu/data-samples/adni-data/).

- Traumatic brain injury: Using TBIBank speech and transcript data, students would estimate functional and cognitive-communication status after TBI. Speech/language models and RL would be used to select fewer, more informative assessment tasks; data: [TBIBank](https://talkbank.org/tbi/access/).

- Texas hospital data: Using Texas DSHS/THCIC inpatient, outpatient, and emergency-department encounter data, students would first explore large structured hospital records. Possible topics include outcome prediction, claims representation learning, and healthcare utilization or disparities analysis; data: [Inpatient](https://www.dshs.texas.gov/center-health-statistics/texas-health-care-information-collection/download-and-purchase-data/texas-inpatient-public-use-data-file-pudf), [Outpatient](https://www.dshs.texas.gov/chs/thcic/downloadandpurchasedata/outpatientPUDF), and [Emergency Department](https://www.dshs.texas.gov/center-health-statistics/texas-health-care-information-collection/download-and-purchase-data/texas-emergency-department-data-public-use-data-file).

- Medical Training 
    - Sequential diagnosis for medical training (https://arxiv.org/abs/2506.22405)
    - Patient Simulator: Patient Psi: https://arxiv.org/abs/2405.19660; patientSim: https://openreview.net/forum?id=1THAjdP4QJ; roleplay-doh: https://aclanthology.org/2024.emnlp-main.591/; https://arxiv.org/abs/2505.02428
    - MedSimAI: https://arxiv.org/abs/2503.05793; https://arxiv.org/pdf/2501.13957
    - CultureLLM: https://arxiv.org/pdf/2402.10946

- Thematic Analysis for Medical Transcript
    - TA: https://arxiv.org/abs/2509.17167
    - https://dl.acm.org/doi/10.1145/3696410.3714595

- Heart Failure Project using LLM agents for stress management
    - https://www.sciencedirect.com/science/article/pii/S1071581925000710; https://pmc.ncbi.nlm.nih.gov/articles/PMC12487504/pdf/12888_2025_Article_7391.pdf; https://dl.acm.org/doi/10.1145/3717511.3747062

- Agents for Care Navigation Tool: https://pmc.ncbi.nlm.nih.gov/articles/PMC11285660/

- Clinical Trial (https://clinicaltrials.gov/ and MIMIC)
    - LLM for patient chart review (https://www.nature.com/articles/s41746-025-01433-4)
    - TrialGPT: https://www.nature.com/articles/s41467-024-53081-z
    - Criteria2SQL: https://pubmed.ncbi.nlm.nih.gov/38697494/
    - Text2SQL reasoning: https://arxiv.org/abs/2504.15077

- Mental Health Counseling
    - https://aclanthology.org/2025.findings-naacl.418.pdf
    - CARE-RAG: https://arxiv.org/abs/2511.15994
    - Systematic Review: https://mental.jmir.org/2025/1/e78410
    - https://www.nature.com/articles/s44184-024-00056-z

- Others
    - CPT coding for surgery reports: https://ai.nejm.org/doi/full/10.1056/AIdbp2300040
    - LongCOVID Question and Answer: https://arxiv.org/abs/2510.15782
    - Pathology Imaging Diagnosis: https://github.com/embedded-robotics/path-rag
    - LLM for clinical decision support (triage: https://www.nature.com/articles/s41746-025-01684-1)
    - Agentic AI for pre-op and post-op care for surgery center: https://bmcmusculoskeletdisord.biomedcentral.com/articles/10.1186/s12891-023-06607-3
    - PTSD prediction (LLM tabular data prediction)
    - Stroke prediction (time series, graph mining)

- Datasets:
    - MedHELM: LLM for different clinical tasks (https://crfm.stanford.edu/helm/medhelm/latest/)
    - LLM for clinical QA (PubMed QA, MedQA, https://arxiv.org/html/2402.16040v3)
    - MedAgent Benchmark: https://ai.nejm.org/doi/full/10.1056/AIdbp2500144

## More Examples

### General
- [Using ChatGPT for health risk prediction](https://arxiv.org/abs/2210.10723)
- [Deep learning classification to yield diagnosis classification](https://arxiv.org/pdf/2003.00827.pdf)
- [Using Shapley to understand disparity](https://arxiv.org/pdf/2111.08168.pdf)
- [Explainable AI on COVID patients](https://www.medrxiv.org/content/10.1101/2020.06.07.20124933v1.full.pdf)
- [Longitudinal patient stratification](https://proceedings.mlr.press/v158/carr21a/carr21a.pdf)
- [eICU length of stay prediction](https://proceedings.mlr.press/v158/carr21a/carr21a.pdf)
- [Explainable AI: DeepLift for readmission prediction](https://proceedings.mlr.press/v158/carr21a/carr21a.pdf)
- [Patient embedding](https://proceedings.neurips.cc/paper/2018/file/934b535800b1cba8f96a5d72f72f1611-Paper.pdf)
- [Patient feature importance using feature vector](https://arxiv.org/pdf/2111.05898.pdf)
- [Temporal patient data encoding](https://arxiv.org/pdf/2011.11235.pdf)
- [Confounding factor identification](https://arxiv.org/pdf/2011.08753.pdf)

### LLLM Agents (Research Frontend)
- [CoALA, could be a framework which can be used for LLM agent for healthcare domain](https://arxiv.org/abs/2309.02427)
- [World Model, This one is more for robot agents, not sure how to apply it to healthcare.](https://arxiv.org/pdf/2305.14992.pdf)
- [LLM and social reasoning](https://arxiv.org/pdf/2306.15448.pdf)
- [Dissecting CoT](https://arxiv.org/pdf/2305.18869.pdf)
- [Meta in context learning](https://arxiv.org/abs/2110.15943)
- [Large Language model meets world model](https://arxiv.org/pdf/2305.10626.pdf)
- [In-context reasoning](https://arxiv.org/pdf/2305.06349.pdf)
- [PlanBench, benchmark for planning of LLM (but more for robotics)](https://arxiv.org/abs/2206.10498)
- [Interactive planning in Openworld](https://arxiv.org/abs/2302.01560)
- [Concept grounding in specific domains](https://openreview.net/attachment?id=sq4o3tjWaj&name=pdf)
- [Agent reasoning and planning](https://arxiv.org/pdf/2312.05230.pdf)
- [Knowledge graph in reasoning](https://proceedings.neurips.cc/paper_files/paper/2021/file/d367eef13f90793bd8121e2f675f0dc2-Paper.pdf)
- [Microsoft AutoGen agent for LLM (Go to Publications for ideas.)](https://www.microsoft.com/en-us/research/project/autogen/(Chi%20Wang))

### Synthetic Data
- [Synthicity](https://github.com/vanderschaarlab/synthcity)

### Ethical and Fairness LLM
- [Impersonation in context learning](https://arxiv.org/abs/2305.14930)

### LLM For Biology
- [Protein finetuning for PPI](https://www.mlsb.io/papers_2023/Parameter-Efficient_Fine-Tuning_of_Protein_Language_Models_Improves_Prediction_of_Protein-Protein_Interactions.pdf)
- [BioCLIP for image and text pair for protein](https://openreview.net/forum?id=LvlqEaXJbe)

### Medical VQA
- [BLIP](https://huggingface.co/docs/transformers/model_doc/blip), has better performance than CLIP
- [NeMO](https://www.nvidia.com/en-us/ai-data-science/generative-ai/nemo-framework/), NVIDIA Healthcare for medical imaging
- [LLaVA-Med](https://github.com/microsoft/LLaVA-Med,%20https://arxiv.org/pdf/2306.00890.pdf)
- [InstructBLIP](https://arxiv.org/abs/2305.06500) (instruction tuning)
- [Visual instruction tuning](https://arxiv.org/abs/2304.08485)
- [Aurora](https://arxiv.org/abs/2305.08381), efficient fine-tuning from multimodality data
- [Image and text alignment using few-shot learning](https://arxiv.org/abs/2301.11990)
- [Expert knowledge for medical VQA](https://arxiv.org/pdf/2307.11986.pdf)

### GPT

- [HuggingGPT, solving issues using GPT and huggingface tools](https://arxiv.org/pdf/2303.17580.pdf)
- [Self alignment](https://arxiv.org/abs/2305.03047)
- [Directional Prompting](https://arxiv.org/abs/2302.11520)
- [Post-hoc explanation to improve LLM](https://arxiv.org/pdf/2305.11426.pdf)
- [Instructional tuning](https://arxiv.org/abs/2306.04751)

### XAI

- [Concept-based explanation](https://openreview.net/pdf?id=8AB7AXaLIX5)
- [Su-In Lee](https://aims.cs.washington.edu/su-in-lee) and her team [applied simple shape methods to various healthcare domains](https://www.medrxiv.org/content/10.1101/2023.06.07.23291119v1.full.pdf) with great success. Explanation has to be tied together with context and user relevance. The evaluation metrics for explainability should be faithful to dataset, faithful to algorithm, and useful to users, 

### Dataset

- [Quilt-1M](https://arxiv.org/abs/2306.11207), 1M image-text pairs for pathology
- [DataComp](https://www.datacomp.ai/), 12.8 Billion image and text pairs for common crawl
- [Quilt-LLaVA](https://arxiv.org/abs/2312.04746) has 107K image and text pairs for pathology images
- [INSPECT](https://arxiv.org/abs/2311.10798), Chest X-ray integrated dataset
- [Multimodal](https://arxiv.org/pdf/2311.04937.pdf#:~:text=MC%2DBEC%20focuses%20on%20clinically,test%20splits%20and%20evaluation%20metrics.) benchmark dataset for emergency care
- [EHRShot](https://arxiv.org/abs/2307.02028), benchmark for few-shot evaluation of LLM
- [EHRXQA](https://arxiv.org/abs/2310.18652), chest x-ray VAQ dataset

## Project Steps

### Step 1: Form a Project Plan

Once you have a team and potential topic, you'll need to create a plan for executing your project. Start by creating objectives and a scope for your project. Make sure to give yourself plenty of time to analyze the results, write your report, and record your final presentation.  

If you have need help shaping and scoping your project, feel free to visit Office Hours for guidance. 

### Step 2: Write your Report

Write an approximately 5-10 page report about your findings. We recommend that you use the [ACM workshop paper template](https://authors.acm.org/proceedings/production-information/taps-production-workflow) for formatting. 

Your report should include: 

- Introduction - Clearly state the problem you wanted to solve. Be persuasive, and convince your readers that this problem is important.
- Related Work - List 2 or 3 related projects and how they dealt with the same or a similar problem. You can try starting your search on [Google Scholar](https://scholar.google.com/). It is even better to choose peer-reviewed articles from journals or conferences related to your topic. You have access to a wide selection of scholarly journals through the [library catalogs](https://www.lib.utexas.edu/). 
- Methodology - Outline the methods you took to deal with the problem you laid out in the introduction section. This section must include at least one figure that illustrates your workflow. Your figure may detail how data was collected and processed or how your methods were implemented and applied.
- Result - Outline your major results. Tell your readers about the impact or usefulness of what you discovered.
- Conclusion - Summarize your project. Then, point out the future directions or things can be improved or expanded upon in the future.

### Step 3: Record Your Presentation

After you have completed your report, record a presentation about your project that tells your audience all about your work. This presentation should be approximately 5-10 minutes and should include:

- Introduction - What is your project about? Why is it important?
- Method - Details about your methods including data and methodology.
- Results - What are your major results and their implications?
- Future Directions - What are things that you would do differently if you had the chance to redo the project? What are the future directions do you think the project could go in?
- Demo (optional) - Show your code or do a short demo of your project.

You are required to use slides to present this information. There are a lot of options for recording a slide deck with audio or video, including the tools built into PowerPoint, Zoom, and Panopto. 

Once you have your video file, upload it into the assignment folder in Panopto. Please label your video with the last names and first initials of all team members. 

## Deliverables

1. A report of approximately 5-10 pages using the ACM template 
2. Presentation slides
3. Code (notebook or link to your Github or other codebase). Ensure it is properly shared.
4. Presentation video (~ 5-10 min.) 
