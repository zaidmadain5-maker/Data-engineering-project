# ChatGPT Usage Record — Milestone 1

**Tool:** ChatGPT  
**Model/version:** GPT-6  
**Milestone:** 1 — Data Acquisition, Profiling & Cleaning  
**Coverage:** REST Countries extraction, cleaning, profiling, visualizations, report preparation, and GitHub publishing.  
**Record status:** Summary/reconstruction, not a verbatim transcript.

> Transparency note: This document summarizes the relevant assistance recorded in the available project conversation context.

## 1. Data extraction

The project used the REST Countries API. The v3.1 endpoint was no longer suitable, so the project moved to the v5 API, which required an API key. ChatGPT helped with the extraction and pagination approach. The student configured the API key locally as an environment variable and ran the extraction script. The resulting raw JSON contained 254 country/territory records.

**Security:** The API key is intentionally not included in this record or the repository. It should remain outside source control.

## 2. Flattening and cleaning

The cleaning workflow used pandas to load the raw JSON and flatten nested fields into tabular columns, including country name, ISO alpha-3 code, capital, region, subregion, area, population, languages, currencies, borders, government type, and landlocked status.

The student ran the cleaning script and checked the resulting shape, missing-value counts, data types, summary statistics, and region counts. The cleaned dataset contained 254 rows and 12 columns.

The recorded missing-value counts included 4 country codes, 5 capitals, 5 subregions, 1 language, 3 currencies, 86 border entries, and 16 government types. The discussed strategy was to preserve legitimate missing values rather than invent values where the source did not provide them. Empty text values were normalized to missing values, and duplicate country names were checked/removed.

## 3. Git and GitHub publishing

ChatGPT guided the student through checking Git status, staging the updated cleaning script , committing the changes, connecting the local repository to the shared GitHub repository, authenticating with the student's own GitHub account, and pushing the `master` branch.

The push succeeded. The student verified that the repository's `master` branch displayed the `data` and `src` folders, `.gitignore`, and the profiling PDF.

The original repository `main` branch and the student's `master` branch had unrelated commit histories, so GitHub could not create a normal pull request between them. The conversation recommended that the repository owner make `master` the default branch rather than attempting an unsafe merge.

## 4. Critical use and student verification

**Complete this section yourself before submission. Do not leave it as an AI-written claim.**

- **What I used from ChatGPT:** [We mainly used ChatGPT as a reference when we faced difficulties or were unsure about how certain parts of the project worked. We preferred asking for explanations and clarification so we could understand the concepts and apply them ourselves rather than simply relying on ready-made solutions.

One of the areas where we needed clarification was working with the REST Countries API, especially understanding how the returned JSON data was structured.

Another area where we asked for help was data cleaning, particularly understanding how  Certain missing values should be handled and whether they should be removed, filled, or preserved depending on the information available in the original dataset.
.

Finally, we asked for some troubleshooting help when working with Git and GitHub, mainly to understand the commands involved in committing changes and uploading our project to the shared repository.
]

## 5. Scope of AI assistance

ChatGPT was used for explanations, code-related help, and Git/GitHub troubleshooting.
