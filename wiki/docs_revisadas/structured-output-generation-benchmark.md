# Structured Output Generation Benchmark

## Introduction

Recent advancements in Large Language Models (LLMs) have facilitated various intelligent applications such as automatic web search or software development. Among these applications, generating content in predefined formats, with JSON being one of the most widely used formats for structured data exchange, configuration, and API interaction, has emerged as a widely utilized feature for integrating language models with various automatic systems and pipelines.

Several methods exist for generating JSON strings from LLMs. Prompting is a simple approach that works well for basic schemas but struggles with complex logic due to the model's limited capacity. Tool calls can convert model output into JSON, but often miss certain schema-specific syntax, leading to incomplete or incorrect results. Constraint decoding methods like Outlines generate valid JSON independently of the model’s schema capabilities but can reduce output quality and are time-consuming due to the need for finite-state machines.

The underlying challenge is generating valid JSON strings for intricate schemas, compounded by a lack of comprehensive benchmarks to evaluate model performance on such complex tasks. This study aims to analyze and enhance LLMs' capacity in generating valid JSON strings according to a given schema. Initially, we have developed the SchemaBench comprising around 40K diverse JSON schemas to identify primary challenges that models encounter during the generation of JSON strings.

### Data Collection

SchemaBench is designed to evaluate the structured output generation capabilities of large language models under realistic and complex schema constraints. To achieve this, we crawled a total of $108,528$ schema files from the JSON Schema Store <sup>3</sup> and GitHub. These schema files were selected to represent a wide range of applications, domains, and complexity levels, ensuring the diversity and representativeness of SchemaBench.

To focus on schemas that do not rely on external resources, we parsed any external URIs referenced within the schemas (both relative and absolute URI), filtering out those containing inaccessible external URIs. This reduced the dataset to $46,280$ schemas. The relevant content from these URIs was then merged into the schemas, forming our basic schema data.

Following this, a rigorous filtering and validation process ensured that the schemas complied with JSON Schema syntax and conventions. As a result, we removed $5,574$ schemas that did not meet these requirements. The remaining schemas were divided into a training set and a test set, containing $36,960$ and $3,746$ schemas respectively, which were used for constructing the training and testing datasets.

### Schema-only Generation

The Schema-only Generation task evaluates LLMs' ability to generate structured output that strictly follows a given schema. We identified three key challenges, each addressed by a specific sub-task:

1. **Complex Schema**: Tests the model's ability to navigate intricate schemas with references and logical compositions.
2. **Custom Formats**: Focuses on interpreting natural language instructions in schema descriptions, requiring models to follow custom formatting rules commonly found in real-world applications.
3. **Escape Translation**: Challenges the model to generate valid JSON strings while correctly handling control characters and escape sequences.

#### Complex Schema

This task requires LLMs to generate a valid JSON string under the constraint of a given schema. During validation, we first check if the output string is a valid JSON. If it is valid, we then use the Python jsonschema library to verify if the generated JSON string strictly adheres to the provided schema constraints.

#### Custom Formats

This task involves modifying specific fields in the original schema to adhere to specialized rules, such as phone numbers, file paths (for Linux or Windows), strong password criteria, RGB color codes, base64-encoded strings, or other custom constraints. These rules are expressed as flexible, non-strict guidelines in field descriptions.

#### Escape Translation

This sub-task tests the LLM's ability to properly handle and escape special characters in strings. The LLM is given a string with special characters that must be escaped correctly and then inserted into a randomly selected field within a nested schema. Evaluation focuses on whether the LLM generates a valid JSON string, as improper escaping can break its validity. It also verifies that the special string is correctly inserted into the designated field.

### Schema-constrained Reasoning

In addition to simply generating valid JSON strings that conform to schema constraints, real-world applications often require LLMs to perform specific tasks. We conduct the schema-constrained reasoning test for two main reasons: First, generating answers in JSON may hurt the models' performance [^14]. An ideal model should deliver the same performance while it generates in JSON. Second, by checking the correctness of the answer, we can assess the quality of the generated JSON, surpassing the trivial schema checkings.

Thus, several common reasoning-focused datasets were adapted into schema-constrained reasoning tasks, including GSM8K [^28], MATH-500 [^29], MMLU [^30], and ARC-Challenge [^31]. We convert them to test the model's reasoning capabilities while adhering to schema rules. A detailed description of the reasoning schemas can be found in Appendix A.

### Failure Mode Analysis

To assess the limitations of current LLMs in JSON generation, we perform a comprehensive failure mode analysis by testing four widely used models on previously generated tasks using greedy decoding. The results are presented in Figure 3. GPT-4o [^1] stands out to be the best model but still obtained $13\%$ validation error and $8\%$ parser error, indicating its occasional failure to generate valid JSON strings. During testing with these three open-sourced models, we observed more parser errors compared to GPT-4o, suggesting that these models tend to produce unresolvable strings.

Another common failure for the models tested is data format errors, including pattern errors, type errors, and enum errors. These kinds of errors indicate unexpected content generation by the model. Specifically, all models seem to have a similar level of pattern error of $5\%$, dangerously close to patterns included in our test set. This indicates that when we use regex patterns in JSON schemas, these models could easily fail to follow them.

## Schema Reinforcement Learning

A straightforward approach to improve LLMs' ability to generate JSON outputs is to conduct SFT [^1]. However, in practice, we encounter a significant challenge: the absence of high-quality, valid JSON strings that conform to the schemas we've collected. In constructing the training set for SchemaBench, we explored several methods to obtain such JSON samples, including using automatic JSON generators and model-based prompting.

Instead of relying solely on manually curated datasets, we propose Schema Reinforcement Learning (SRL) by leveraging the model itself to generate required valid JSON strings during training, allowing it to iteratively improve its performance in generating structured data. Building upon the framework presented in PRIME [^35], we incorporate an online reinforcement learning approach to enhance the model's further.

Our algorithm is structured into three main phases:

1. **Sampling Phase**: During this phase, we reuse tasks defined in SchemaBench as task templates and generate diverse responses from the model. Each task is sampled multiple times to identify the most appropriate task for current training objectives.
2. **Rewarding Phase**: In this phase, we obtain rewards from both the schema validator $r_{s}$ and the reward model $r_{\phi}$. The advantage for the $i$-th response is computed as follows:
   \[
   A^{i} = r(\mathbf{y}_{i}) - \frac{1}{K-1}\sum_{j\neq i}r(\mathbf{y}_{j})
   \]
3. **Updating Phase**: After obtaining rewards from the validator and reward model, we update both the reward model $r_{\phi}$ and the policy model $\pi_{\theta}$.

Our algorithm is structured into three main phases:

1. **Sampling Phase**: During this phase, we reuse tasks defined in SchemaBench as task templates and generate diverse responses from the model. Each task is sampled multiple times to identify the most appropriate task for current training objectives.
2. **Rewarding Phase**: In this phase, we obtain rewards from both the schema validator $r_{s}$ and the reward model $r_{\phi}$. The advantage for the $i$-th response is computed as follows:
   \[
   A^{i} = r(\mathbf{y}_{i}) - \frac{1}{K-1}\sum_{j\neq i}r(\mathbf{y}_{j})
   \]
3. **Updating Phase**: After obtaining rewards from the validator and reward model, we update both the reward model $r_{\phi}$ and the policy model $\pi_{\theta}$.

Our algorithm is structured into three main phases:

1. **Sampling Phase**: During this phase, we reuse tasks defined in SchemaBench as task templates and generate diverse responses from the model. Each task is sampled multiple times to identify the most appropriate task for current training objectives.
2. **Rewarding Phase**: In this phase, we obtain rewards from both the schema validator $r_{s}$ and the reward model $r_{\phi}$. The advantage for the $i$-th response is computed as follows:
   \[
   A^{i} = r(\mathbf{y}_{i}) - \frac{1}{K-1}\sum_{j\neq i}r(\mathbf{y}_{j})
   \]
3. **Updating Phase**: After obtaining rewards from the validator and reward model, we update both the reward model $r_{\phi}$ and the policy model $\pi_{\theta}$.

Our algorithm is structured into three main phases:

1. **Sampling Phase**: During this phase, we reuse tasks defined in SchemaBench as task templates and generate diverse responses from the model. Each task is sampled multiple times to identify the most appropriate task for current training objectives.
2. **Rewarding Phase**: In this phase, we obtain rewards from both the schema validator $r_{s}$ and the reward model $r_{\phi}$. The advantage for the $i$-th response is computed as follows:
   \[
   A^{i} = r(\mathbf{y}_{i}) - \frac{1}{K-1}\sum_{j\neq i}r(\mathbf{y}_{j})
   \]
3. **Updating Phase**: After obtaining rewards from the validator and reward model, we update both the reward model $r_{\phi}$ and the policy model $\pi_{\theta}$.

Our algorithm is structured into three main phases:

1. **Sampling Phase**: During this phase, we reuse tasks defined in SchemaBench as task templates and generate diverse responses from the model. Each task is sampled multiple times to identify the most appropriate task for current training objectives.
2. **Rewarding Phase**: In this phase, we obtain rewards from both the schema validator $r_{s}$ and the reward model $r_{\phi}$. The advantage for the $i$-th response is computed as follows:
   \[
   A^{i} = r(\mathbf{y}_{i}) - \frac{1}{K-1}\sum_{j\neq i}r(\mathbf{y}_{j})
   \]
3. **Updating Phase**: After obtaining rewards from the validator and reward model, we update both the reward model $r_{\phi}$ and the policy model $\pi_{\theta}$.

Our algorithm is structured into three main phases:

1. **Sampling Phase**: During this phase, we reuse tasks defined in SchemaBench as task templates and generate diverse responses from the model. Each task is sampled multiple times to identify the most appropriate task for current training objectives.
2. **Rewarding Phase**: In this phase, we obtain rewards from both the schema validator $r_{s}$ and the reward model $r_{\phi}$. The advantage for the $i$-th response is computed as follows:
   \[
   A^{i} = r(\mathbf{y}_{i}) - \frac{1}{K-1}\sum_{j\neq i}r(\mathbf{y}_{j})
   \]
3. **Updating Phase**: After obtaining rewards from the validator and reward model, we update both the reward model $r_{\phi}$ and the policy model $\pi_{\theta}$.

Our algorithm is structured into three main phases:

1. **Sampling Phase**: During this phase, we reuse tasks defined in SchemaBench as task templates and generate diverse responses from the model. Each task is sampled multiple times to identify the most appropriate task for current training objectives.
2. **Rewarding Phase**: In this phase, we obtain rewards from both the schema validator $r_{s}$ and the reward model $r_{\phi}$. The advantage for the $i$-th response is computed as follows:
   \[
   A^{i} = r(\mathbf{y}_{i}) - \frac{1}{K-1}\sum_{j\neq i}r(\mathbf{y}_{j})
   \]
3. **Updating Phase**: After obtaining rewards from the validator and reward model, we update both the reward model $r_{\phi}$ and the policy model $\pi_{\theta}$.

Our algorithm is structured into three main phases:

1. **Sampling Phase**: During this phase, we reuse tasks defined in SchemaBench as task templates and generate diverse responses from the model. Each task is sampled multiple times to identify the most appropriate task for current training objectives.
2. **Rewarding Phase**: In this phase, we obtain rewards from both the schema validator $r_{s}$ and the reward model $r_{\phi}$. The advantage for the $i$-th response is computed as follows:
   \[
   A^{i} = r(\mathbf{y}_{i}) - \frac{1}{K-1}\sum_{j\neq i}r(\mathbf{y}_{j})
   \]
3. **Updating Phase**: After obtaining rewards from the validator and reward model, we update both the reward model $r_{\phi}$ and the policy model $\pi_{\theta}$.

Our algorithm is structured into three main phases:

1. **Sampling Phase**: During this phase, we reuse tasks defined in SchemaBench as task templates and generate diverse responses from the model. Each task is sampled multiple times to identify the most appropriate task for current training objectives.
2. **Rewarding Phase**: In this phase, we obtain rewards from both the schema validator $r_{s}$ and the reward model $r_{\phi}$. The advantage for the $i$-th response is computed as follows:
   \[
   A^{i} = r(\mathbf{y}_{i}) - \frac{1}{K-1}\sum_{j\neq i}r(\mathbf{y}_{j})
   \]
3. **Updating Phase**: After obtaining rewards from the validator and reward model, we update both the reward model $r_{\phi}$ and the policy model $\pi_{\theta}$.

Our algorithm is structured into three main phases:

1. **Sampling Phase**: During this phase, we reuse tasks defined in SchemaBench as task templates and generate diverse responses from the model. Each task is sampled multiple times to identify the most appropriate task for current training objectives.
2. **Rewarding Phase**: In this phase, we obtain rewards from both the schema validator $r_{s}$ and the reward model $r_{\phi}$. The advantage for the $i$-th response is computed as follows:
   \[
   A^{i} = r(\mathbf{y}_{i}) - \frac{1}{K-1}\sum_{j\neq i}r(\mathbf{y}_{j})
   \]
3. **Updating Phase**: After obtaining rewards from the validator and reward model, we update both the reward model $r_{\phi}$ and the policy model $\pi_{\theta}$.

Our algorithm is structured into three main phases:

1. **Sampling Phase**: During this phase, we reuse tasks defined in SchemaBench as task templates and generate diverse responses from the model. Each task is sampled multiple times to identify the most appropriate task for current training objectives.
2. **Rewarding Phase**: In this phase, we obtain rewards from both the schema validator $r_{s}$ and the reward model $r_{\phi}$. The advantage for the $i$-th response is computed as follows:
   \[
   A^{i} = r(\mathbf{y}_{i}) - \frac{1}{K-1}\sum_{j\neq i}r(\mathbf{y}_{j})
   \]
3. **Updating Phase**: After obtaining rewards from the validator and reward model, we update both the reward model $r_{\phi}$ and the policy model $\pi_{\theta}$.

Our algorithm is structured into three main phases:

1. **Sampling Phase**: During this phase, we reuse tasks defined in SchemaBench as task templates and generate diverse responses from the model. Each task is sampled multiple times to identify the most appropriate task for current training objectives.
2. **Rewarding Phase**: In this phase, we obtain rewards from both the schema validator $r_{s}$ and the reward model $r_{\phi}$. The advantage for the $i$-th response is computed as follows:
   \[
   A^{i} = r(\mathbf{y}_{i}) - \frac{1}{K-1}\sum_{j\neq i}r(\mathbf{y}_{j})
   \]
3. **Updating Phase**: After obtaining rewards from the validator and reward model, we update both the reward model $r_{\phi}$ and the policy model $\pi_{\theta}$.

Our algorithm is structured into three main phases:

1. **Sampling Phase**: During this phase, we reuse tasks defined in SchemaBench as task templates and generate diverse responses from the model. Each task is sampled multiple times to identify the most appropriate task for current training objectives.
2. **Rewarding Phase**: In this phase, we obtain rewards from both the schema validator $r_{s}$ and the reward model $r_{\phi}$. The advantage for the $i$-th response is computed as follows:
   \[
   A^{i} = r(\mathbf{y}_{i}) - \frac{1}{K-1}\sum_{j\neq i}r(\mathbf{y}_{j})
   \]
3. **Updating Phase**: After obtaining rewards from the validator and reward model, we update both the reward model $r_{\phi}$ and the policy model $\pi_{\theta}$.

Our algorithm is structured into three main phases:

1. **Sampling Phase**: During this phase, we reuse tasks defined in SchemaBench as task templates and generate diverse responses from the model. Each task is sampled multiple times to identify the most appropriate task for current training objectives.
2. **Rewarding Phase**: In this phase, we obtain rewards from both the schema validator $r_{s}$ and the reward model $r_{\phi}$. The advantage for the $i$-th response is computed as follows:
   \[
   A^{i} = r(\mathbf{y}_{i}) - \frac{1}{K-1}\sum_{j\neq i}r(\mathbf{y}_{j})
   \]
3. **Updating Phase**: After obtaining rewards from the validator and reward model, we update both the reward model $r_{\phi}$ and the