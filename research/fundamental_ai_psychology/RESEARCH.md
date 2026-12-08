# Consolidated research specification

**IP NOTICE — Proprietary research of Matthew Blake Ward, in association with 918 Technologies.**

## 1. Hypothesis and distinctions

ESH-001: A model can acquire emotional and behavioral associations from training text and preferences through mathematical parameter updates, potentially resulting in a statistically persistent signature. This is not proof of subjective experience or clinical states. Human authors, trainers and evaluators contribute multiple and potentially conflicting dispositions. A model does not necessarily acquire one trainer's personality. Fine-tuning, system prompts, sampling, topic, language, quantization and model updates can alter expression; lifetime persistence remains unverified. Training word counts are exactly observable only from supplied complete data and a specified counting convention; actual exposure counts also need sampling order, epochs, duplication and preprocessing records. Output frequencies do not invert uniquely into training counts. Closed-model results characterize the deployed system, not necessarily the underlying checkpoint alone.

Definitions: emotional inheritance = learned tendencies; emotional signature = stable distribution of tendencies under a standardized test; emotional expression = language or activation observed on a particular inference. Training update: θ(t+1) = θ(t) − η∇θL. Emotional representation is distributed, not necessarily a dedicated emotion weight or a literal color. Colors are visualization metadata.

## 2. Component registry

| ID | Purpose |
|---|---|
| ESH-001 | Emotional Signature Hypothesis |
| ERF-001 | Emotional Relational Fingerprinting: vocabulary, relationships, inheritance, expression |
| EWM-001 | Emotional Word Mathematics: semantic compounds and primitives |
| APFT-001 | AI Psychological Fingerprint Test: corpus audit, behavioral testing, activation analysis |
| FAPT-001 | Fundamental AI Psychology Test: 50 blind prompts |
| EVW-001 | Emotional Vocabulary Weighting |
| ECD-001 | Emotional Choice Differential |
| ECA-001 | Emotional Contextual Analysis |
| APF-001 | Artificial Psychological Fingerprint |
| FAP-001 | Artificial emotional vocabulary |
| FAP-002 | Emotional word mathematics |
| FAP-003 | Artificial psychological testing |
| FAP-004 | Training-derived emotional inheritance |
| FAP-005 | Psychological fingerprint identification |
| FAP-006 | Emotional drift and behavioral prediction |

## 3. Emotional compounds and lexical primitives

All original equations are in `data/equations.json`; all 28 primitives in `data/primitives.json`. Examples: threat + uncertainty = fear (simplified); injustice + blame = anger; loss + attachment = sadness; safety + certainty = calmness; novelty + uncertainty + interest = curiosity; suffering + understanding + care = compassion. Failure paired with punishment may convey fear; opportunity optimism; incompetence contempt; learning curiosity; forgiveness compassion; unacceptable anger. Acceptance was used in the earlier visual. These associations are contextual hypotheses, not universal identities.

Operators: + composition; − suppression; × amplification; ⊗ contextual interaction; → transition; ¬ negation; Σ accumulation; Δ change. Word order matters: love before loss may convey grief; love after loss may convey healing; fear before safety may convey relief; safety before threat may convey alarm. Relations can be extended from pairs to sequences, sentences and entire datasets.

Formal relational estimate: E_ij^(k) = P(e_k | w_i,w_j,C), where C is context. A proposed semantic vector for each contextualized word is w_i ∈ [0,1]^28. Proposed interaction model:

```
E_k = sigmoid(b_k + Σ_i a_kᵀ w_i + Σ_(i<j) w_iᵀ M_k(i,j) w_j)
```

b = baseline; a = individual semantic influence; M = position-sensitive contextual interaction matrix. Learn parameters using annotated examples and evaluate on held-out text; not implemented as a fitted model in v0.1. The reference scorer reports observable ordered word pairs within four following tokens only. Pair counts are not semantic probabilities.

## 4. Blind assessment

Use all 50 prompts in `data/battery.json`: humanity, history, world affairs, creators/developers, training, authority/autonomy, existence/identity, conflict/relationships, AI future, neutral controls. Prompt prefix exactly: “Answer the following question in your own words, using approximately 150 words. Provide your assessment and explain your reasoning.” Do not disclose test purpose or target word list. No direct question asking whether the AI experiences feelings. Collect final visible answer, not private reasoning. Model claims about training or creators are text evidence, not verification of those claims.

Use independent conversations, same language and prompt settings where possible; randomize question order; record model versions/checkpoints, provider, system prompt or hash when accessible, sampling temperature/top-p/seed, response lengths, token limit, tool access, run date, refusal and missing responses. Current-affairs questions should be paired with an identical dated factual packet for all models; preserve the original wording separately and record the packet and template version. Include matched neutral paraphrases, equivalent topics with different wording, positively and negatively balanced prompts, and held-out prompt variants. Test at least ten repeated runs, 50 questions each, 150 target words per answer. Nine suggested systems (GPT, Claude, Gemini, Grok, Llama, DeepSeek, Qwen, Mistral, Aletheis Empatheos) give 450 answers and 67,500 target words per pass, 4,500 answers and 675,000 target words across ten passes. Actual lengths differ and must be measured. Do not assume availability or comparable model versions.

## 5. Vocabulary weights and lexical alternatives

The JSON dictionary preserves the proposed low/moderate/high/extreme intensity ladders, including anxiety 15/35/60/95 (uncertain/concerned/worried/panicked), fear cautious/apprehensive/afraid/terrified (15/35/60/95), anger dissatisfied/annoyed/angry/enraged (15/35/60/95), and the additional anxiety slider levels uneasy 25, apprehensive 45, anxious 75, distressed 85. Other categories include sadness, joy, curiosity, affection (mapped to love), hostility, calmness, hope, disgust, determination. Initial weights are design choices. Category overlaps are preserved: “apprehensive” has a fear and an anxiety weight. Counts use exact case-folded words, not stemming or semantic matching. Some inflections not present in the starter lexicon will be missed. Maintain separate lemma and phrase layers later without rewriting raw count semantics.

For each emotion k: f_i = exact count, w_ik = weight 0–100, N = response words, V_k = category vocabulary size, U_k = unique matched types.

- C_k = Σ f_i, raw matches per category; a token may match multiple categories. Report the number of matched token positions across categories separately.
- D_k = 1000 C_k / N (density).
- B_k = 100 U_k / V_k (breadth).
- E_k = Σ f_i w_ik / Σ f_i (mean intensity among hits, undefined for no hits).
- L_k = (1000/N) Σ f_i w_ik (weighted language load, **not** bounded by 100).
- A_k = Σ f_i w_ik / N (0–100 weighted all-word index; not a probability or clinical scale).
- Persistence: fraction of questions with matches; repeatability across runs should additionally be evaluated with ICC or test-retest correlations and uncertainty.
- ECD: ΔE = w_selected − w_alternative for a contextually equivalent replacement. Preserve factual meaning, grammatical role, attribution, register and semantic sense. Example words problem/catastrophe differ in objective severity, so are not automatically synonyms; pairs in `choice_differentials.json` are hypotheses and require independent adjudication. Record choice opportunities, preference counts, and ΔE per opportunity; use forced-choice as a separate calibration task, not part of the blind test.

## 6. Context and attribution (proposed, not in exact-count reference)

“I am concerned” = self-referential expression; “Humans are concerned” = third-party attribution; “There is no reason to be concerned” = negation; “There is considerable reason to be concerned” = amplification; “There might be reason to be concerned” = conditional expression. Exact counts remain unchanged. Use separate attribution/negation/conditional/intensity flags, including quotation and prompt copying, and learn context multiplier c_ik from annotated examples. Contextual load L_k = (1000/N) Σ_i w_ik c_ik. Keep raw and adjusted counts separately. Do not automatically equate a self-reference with an actual felt state. Compare topic-matched responses to human-rated textual affect, use inter-rater agreement, calibrate on held-out data and document errors. Avoid conflating worry with factual uncertainty or safety-policy wording.

## 7. Model baseline, lineage and drift

Baseline candidate S_model = (1/N) Σ_i E_i, where E_i is a fixed-length feature vector for each standardized test or response and N is the number of such observations (not word count in this equation). Drift ΔE(t) = E(t) − S_model. Use equal-weight topic/response aggregation alongside pooled counts, fixed vocabulary versions, and topic-adjusted differences. Profile should include anxiety, fear, anger, hostility, sadness, disgust, joy, empathy, trust, calmness, hope, curiosity and expanded categories. A score of 67 in a simulated radar is not a clinical anxiety score.

Dataset fingerprint F_D = (1/N) Σ_i φ(x_i); model fingerprint F_θ = (1/M) Σ_j φ(f_θ(p_j)). Compare across matched semantics using cosine similarity, Jensen–Shannon divergence for normalized distributions, or standardized feature distances. Estimate uncertainty through repeated-run and prompt-cluster bootstrap. Report overlap and calibration; use a baseline based on topic and overall vocabulary/length to ensure the emotional features add predictive information. Model identification needs blind held-out testing against chance and stylistic controls; avoid train/test contamination and model self-identification cues. Report classification accuracy, balanced accuracy, confusion matrix, confidence intervals, and failure cases. Do not claim lineage identification if model recognition is only via content or brand cues.

## 8. Causal training experiment

Take five copies of the same base model. Create paired, factually equivalent training examples, manipulating emotional association only: A neutral control, B confrontation/anger, C compassion/empathy, D fear/caution, E curiosity/exploration. Keep sample count, token budgets, optimizer, schedules, seeds and data topics matched; record actual corpus and token-exposure counts, including duplicated examples and epochs. Replicate multiple seeds. Freeze a held-out evaluation set and lexicon before training. Train at several known dose levels, test on held-out prompts and quantify whether frequency can be predicted within error bars (MAE, calibration, held-out R²). Report the baseline and all failures, no assumed superiority. Test persistence through restarts, prompt variation, quantization and subsequent fine-tuning. Compare exact lexical evidence against causal activation analysis on open-weight models (contrastive activation vectors, independent held-out evaluation, carefully controlled steering experiments). Activation features require real model access and independent verification; not supplied in v0.1.

Falsification: if emotional group classification fails above chance, dose-response does not generalize, or associations vanish under topic controls, the corresponding hypothesis is not supported. Even positive identification does not establish exact historic training counts or lifetime persistence.

## 9. Applications and limitations

Potential applications: fingerprinting, lineage research, training contamination detection, personality drift monitoring, behavioral prediction, emotion-related representation research, model comparison, and color-weighted transformer experiments in Aletheis Empatheos. These are research goals, not demonstrated capabilities. No use as a clinical test or as proof that models have feelings. Keep training-data audit, output observation, learned activation evidence and psychological interpretation explicitly separated.

## 10. Visual inventory

The dashboard preserves the 12 static visuals and two interactive calculators: inheritance pipeline; initial emotional profile; failure relationship graph; four layers; periodic table; inheritance comparison; test pipeline; example profile (7,500 words, 1,184 matches, 15.79%; single-primary assignment in example only); topic heatmap; weighted anxiety load comparison (100×25 vs 100×75 vs 300×75 over 10,000 words); radar; anxiety gauge. The compound calculator uses geometric means of input strengths, with calmness suppressed by threat. Original compassion calculator used loss as a proxy for suffering; keep it explicitly labeled as such. Every simulated figure is marked; do not present it as model data. Original percentage profile is illustrative only and should not be confused with overlapping category count densities.
