## Goal

Perform XAI analysis on an existing healthcare deep learning model to see with what confidence an outcome can be explained.

## Popular Deep Learning Models

| Model Name | Subdomain | Model Type | Parameters | Active Parameters | Reasons why I would use it | Reasons why I wouldn't use it | Link |
| :--------- | :-------- | :--------- | :--------: | :---------------: |:------------------------- | :---------------------------- | :--- |
| LingSante-3.1-flash | Medical reasoning | Mixture of Experts | 560B | 25B | | | https://huggingface.co/inclusionAI/LingSante-3.1-flash |
| LingSante-3.1-air-VL | Medical images and reports | Mixture of Experts | 124B | 5.5B | | | https://huggingface.co/inclusionAI/LingSante-3.1-air-VL |
| medgemma-1.5-4b-it | Medical imaging and text | Image/Text to Text | 4B | - | | | https://huggingface.co/google/medgemma-1.5-4b-it |
| medasr | Medical dictation | Speech to Text | .1B | | | | https://huggingface.co/google/medasr |
| CXformer-base | Chest X-ray | Vision transformer | 86.6M | | | | https://huggingface.co/m42-health/CXformer-base |
| Llama3-Med42-8B | Clinical question answering | LLM | 8B | | | | https://huggingface.co/m42-health/Llama3-Med42-8B |
| BioMistral-7B | Biomedical literature | LLM | 7B | | | | https://huggingface.co/BioMistral/BioMistral-7B |
| Llama3-OpenBioLLM-8B | Biomedical and clinical text | LLM | 8B | | | | https://huggingface.co/aaditya/Llama3-OpenBioLLM-8B |
| ClinicalBERT | Medical notes | | | | | | https://huggingface.co/medicalai/ClinicalBERT |
| RAD-DINO | Chest X-ray | Vision transformer | 86.6M | - | | | https://huggingface.co/microsoft/rad-dino |
| Bio_ClinicalBERT | Medical notes | Masked language model (BERT) | | - | | | https://huggingface.co/emilyalsentzer/Bio_ClinicalBERT |
| CheXNet | Chest X-Ray | Vision CNN | | | | | | Unavailable |

## Model Identification Sources
[Ant Group Begins Open-Weight Release of LingSante Medical AI Models](https://www.unite.ai/ant-group-begins-open-weight-release-of-lingsante-medical-ai-models/)
[The “Open Weight” Revolution in Healthcare: Google Just Handed Developers the Keys to Medical AI](https://medium.com/@joeljohnsonthomas77/the-open-weight-revolution-in-healthcare-google-just-handed-developers-the-keys-to-medical-ai-4340f2ef9811)
[Open-Weight Medical LLMs 2026](https://presenc.ai/research/open-weight-medical-llms-2026)

## XAI Method Review