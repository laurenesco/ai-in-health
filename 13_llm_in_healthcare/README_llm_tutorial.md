## Learning Outcomes

After finishing this assignment, you should be able to say: 

- I have some basic knowledge about LLM prompting methods such as in-context learning.
- I know how to apply LLMs to health-related issues.

## Rationale

The goal of this assignment is to get familiar with generative AI technologies (e.g., ChatGPT) and know how to apply them to understand healthcare issues.

## Instructions

In this tutorial, you will demonstrate how you apply generative AI technologies using synthetic data or publicly available data on healthcare-related issues. Some areas you might explore include (but are not limited to):

1. Summarize medical information and evaluate the summarization;
2. Convert tabular data into text using different prompt engineering methods (e.g., in-context learning, tree of thoughts, chain of thoughts, reasonings of GPT) for disease prediction and analysis;
3. Utilize different LLMs in healthcare (such as [PMC-LlaMA](https://github.com/chaoyi-wu/PMC-LLaMA)) for disease prediction;
4. Medical notes simplification for different patient groups. ([Example](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8861686/))

[This paper from Nature](https://www.nature.com/articles/s43856-023-00370-1) has several application areas using LLMs which contain related references and hopefully can inspire your idea for your LLM tutorial.

Once you have an idea of what you'd like to focus on, create prompts and use data (see note below) to see how you can apply LLMs to it. For full credit, you will need to try several [in-context learning](https://aclanthology.org/2022.deelio-1.10.pdf). and few-shot learning methods and [reasoning methods](https://github.com/atfortes/LLM-Reasoning-Papers). See the rubric below for more information. 

Note: Medical data can not be used or shared directly via OpenAI GPT API or the web interface. There are synthetic patient data that can be used with OpenAI GPT.

Here are some publicly available synthesized data that you can use with OpenAI to analyze:

- [https://synthea.mitre.org/downloads](https://nam12.safelinks.protection.outlook.com/?url=https%3A%2F%2Fsynthea.mitre.org%2Fdownloads&data=05%7C02%7C%7C76578ec2080f4e52f8b708dbfc6a7af8%7C31d7e2a5bdd8414e9e97bea998ebdfe1%7C0%7C0%7C638381306494522768%7CUnknown%7CTWFpbGZsb3d8eyJWIjoiMC4wLjAwMDAiLCJQIjoiV2luMzIiLCJBTiI6Ik1haWwiLCJXVCI6Mn0%3D%7C3000%7C%7C%7C&sdata=KedfUvLhsN7kLaz%2Ftu4jXzexoBrHPnV2uc4Bwvy5Wbk%3D&reserved=0) 7 MB of data with 100 patients
- [https://mitre.box.com/shared/static/9iglv8kbs1pfi7z8phjl9sbpjk08spze.zip](https://nam12.safelinks.protection.outlook.com/?url=https%3A%2F%2Fmitre.box.com%2Fshared%2Fstatic%2F9iglv8kbs1pfi7z8phjl9sbpjk08spze.zip&data=05%7C02%7C%7C76578ec2080f4e52f8b708dbfc6a7af8%7C31d7e2a5bdd8414e9e97bea998ebdfe1%7C0%7C0%7C638381306494522768%7CUnknown%7CTWFpbGZsb3d8eyJWIjoiMC4wLjAwMDAiLCJQIjoiV2luMzIiLCJBTiI6Ik1haWwiLCJXVCI6Mn0%3D%7C3000%7C%7C%7C&sdata=vCxeO8K3LOFXosPgYSSAOohjCIRi39ZaAGe21sYOyHI%3D&reserved=0) 54MB of 10k COVID related data.
- [https://github.com/bepnye/EBM-NLP](https://nam12.safelinks.protection.outlook.com/?url=https%3A%2F%2Fgithub.com%2Fbepnye%2FEBM-NLP&data=05%7C02%7C%7C76578ec2080f4e52f8b708dbfc6a7af8%7C31d7e2a5bdd8414e9e97bea998ebdfe1%7C0%7C0%7C638381306494522768%7CUnknown%7CTWFpbGZsb3d8eyJWIjoiMC4wLjAwMDAiLCJQIjoiV2luMzIiLCJBTiI6Ik1haWwiLCJXVCI6Mn0%3D%7C3000%7C%7C%7C&sdata=w84ZbFYoHnGo3Gz1qQus%2FDoAAjYqct6X2rKDH39f3UA%3D&reserved=0) (this dataset is a text corpus that can be used if we need only text as input)
- [https://data.world/siyeh/synthetic-medical-data](https://data.world/siyeh/synthetic-medical-data)

## Submission

- Your Python code file as a Jupyter notebook (.ipynb) -- with executed code blocks.
- Slides (.pptx or .pdf) that explain:
  - your healthcare issue
  - which medical dataset you made use of
  - prompts that you engineered
  - which methods you employed
  - an evaluation of your results
  - ideas for improvement

Both your presentation and code notebook are required for full credit.

- Please highlight any work intended for bonus credit.
