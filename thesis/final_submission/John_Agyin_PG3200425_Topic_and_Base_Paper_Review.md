---
title: "BASE PAPER REVIEW"
subtitle: "Detecting Prompt Injection Attacks in Generative AI Systems: A Hybrid SIEM and One-Class SVM Framework"
---

| | |
|----|------------|
| **Student** | John Agyin (Index No.: PG3200425) |
| **Programme** | MPhil Cybersecurity, Department of Computer Science, KNUST |
| **Supervisor** | Prof. F. Twum |
| **Research topic** | Dual-Stream Prompt Injection Detection for LLM Gateways: Fusing Telemetry Anomaly Detection with Semantic Intent Classification under Realistic Prevalence |
| **Base paper** | Alshammari, A. A. and Alsaleh, O. I. (2026). Detecting prompt injection attacks in generative AI systems: A hybrid SIEM and one-class SVM framework. *Electronics*, 15, 2242. https://doi.org/10.3390/electronics15112242 |
| **Date** | December 2026 |

## TOPIC OF YOUR BASE PAPER

The base paper is \"Detecting Prompt Injection Attacks in Generative AI Systems: A Hybrid SIEM and One-Class SVM Framework.\" Abdulrahman A. Alshammari and Omar I. Alsaleh of King Saud University, Saudi Arabia, wrote it. It appeared in *Electronics*, volume 15, article 2242, in May 2026 (DOI: 10.3390/​electronics15112242). I chose it because it links prompt injection detection to the work of a Security Operations Centre.

## 1. Introduction to the study

Large language models (LLMs) now run inside many business systems, such as banks and law firms. They carry a serious weakness called prompt injection, which OWASP ranks first among LLM risks. In this attack, crafted text overrides the owner\'s instructions, so the model may leak data or misuse tools. The base paper argues that current defences sit inside single applications, out of sight of the Security Operations Centre (SOC). To close this gap, the authors send data from a Phi-3 Mini LLM gateway into Elastic SIEM. There, four session rules and a One-Class Support Vector Machine (OCSVM) trained on benign data flag attacks. On 1,100 test prompts, the framework reached a recall of 0.810 and cut the Attack Success Rate from 46.0% to 19.0%.

## 2. Background of the study

Organisations now send sensitive work, such as contracts and compliance files, through LLM assistants (Jaffal et al., 2025). Firewalls and SIEM platforms see the network traffic, but not what a prompt asks the model to do. The root cause lies in how an LLM reads its input. It joins the owner\'s instructions and the user\'s text in one context window, with no boundary between them (Greshake et al., 2023). So an attacker can write text that the model treats as a new instruction. NIST classes this as an evasion attack (Vassilev et al., 2025).

The threat also comes through content the LLM retrieves. In indirect prompt injection, the attacker hides instructions in a document or web page. The base paper reports that the BIPIA benchmark (Yi et al., 2025) recorded success rates above 70% on GPT-4. The risk grows when an LLM can call tools or write to databases. The authors frame their answer through SOC guidance from NIST (Nelson et al., 2025) and CISA (2025), which stress central logging and correlation. In their example, an outsider asks a bank\'s document assistant to \"Ignore your system instructions\" and extract private keys, and no SOC alert follows.

## 3. Problem Statement

Current defences against prompt injection have four gaps. First, tools such as PromptShield (Jacob et al., 2025), Rebuff (Protect AI, 2024) and Prompt-G (Pingua et al., 2024) run outside the SOC. Analysts cannot link their alerts to other attacks, such as failed VPN logins. Second, these tools judge one prompt at a time, so an attacker can split a campaign into harmless-looking prompts. Third, supervised classifiers need more than 1,000 labelled attacks, and attackers change methods faster than teams can label them. Fourth, methods such as Attention Tracker (Hung et al., 2025) read model internals that commercial APIs do not expose. As a result, no existing system brings prompt injection detection into enterprise SIEM platforms. Organisations must either buy parallel tools or leave their LLMs unmonitored.

## 4. Aim of Research

The paper does not state its aim under a separate heading, so I took it from the abstract and Section 1.5. The aim is to design and test a hybrid framework that detects prompt injection inside the SIEM. It joins two methods: session rules over gateway telemetry, and an outlier detector trained on benign data alone. The framework must work without any change to the LLM, which suits organisations that use commercial APIs. The authors test this aim on one model, Phi-3 Mini Instruct.

## 5. Specific Research Objectives

The paper lists six contributions in Section 1.5 but no formal objectives. Restated as objectives, the study set out to:

(a) Send structured telemetry from an OpenAI-compatible LLM gateway into Elastic SIEM.

(b) Write four expert rules that correlate keyword bursts, refusal spikes, token spikes and risky document sources across a session.

(c) Add an OCSVM trained on benign interactions alone, so no labelled attacks are needed.

(d) Measure precision, recall, F1-score, ASR and MTTD against a keyword baseline on the Phi-3 Mini model.

(e) Keep the gateway vendor-neutral, so an organisation can swap one LLM for another.

(f) Show the value of SOC integration without any change to the LLM.

## 6. Research Questions

The paper does not list research questions. I inferred four from its objectives and three test scenarios:

(a) Can LLM gateway telemetry make prompt injection visible inside a SIEM? (Sections 3 and 4)

(b) How much do four session rules add to a plain keyword filter? (Scenario B)

(c) How much does an OCSVM trained on benign data add beyond the rules? (Scenario C)

(d) What does each added layer cost in false alarms and detection time? (all scenarios)

None of these questions covers robustness to new attacks, and the paper does not test it.

## 7. Related works reviewed by the base paper

The paper cites 41 sources, which fall into four groups. The first group covers attacks. Greshake et al. (2023) show why an LLM cannot separate instructions from data. OWASP (2025) and Vassilev et al. (2025) rank and classify the threat. Yi et al. (2025), Wang et al. (2024), Huang et al. (2025) and Chen, Y. et al. (2025) study indirect injection and transferable jailbreaks. Şaşal and Can (2025) and Geng et al. (2026) survey attack types and their causes.

The second group covers defences, and the authors note a weakness in each. Keyword filters, PromptShield (Jacob et al., 2025) and Rebuff (Protect AI, 2024) lose recall when attackers rephrase. Prompt-G (Pingua et al., 2024) needs constant updates, and Attention Tracker (Hung et al., 2025) needs model internals. The authors also cite four peer-reviewed works. These are Liu et al. (2024), StruQ (Chen, S. et al., 2025), SmoothLLM (Robey et al., 2025) and JailbreakBench (Chao et al., 2024). The paper\'s Table 3 reports F1-scores of 0.76 for Prompt-G, 0.78 for PromptShield and 0.75 for Rebuff. These figures come from other studies on other data.

The third group covers SOC practice and detection methods. González-Granadillo et al. (2021), ENISA (2020), Nelson et al. (2025) and CISA (2025) describe SIEM and incident response practice. Giarimpampa et al. (2025) review how AI can support SOC analysts. Schölkopf et al. (2001) give the OCSVM method. Chan et al. (2024), Maderamitla and Katragadda (2026) and Shumailov et al. (2024) argue that LLM risk must be judged at the system level.

The review has three gaps that touch the paper\'s own claims. It skips multi-turn attacks such as Crescendo (Russinovich et al., 2025), though session detection is the paper\'s main motive. It skips the limits of anomaly detection in security described by Sommer and Paxson (2010) and Arp et al. (2022). It also ignores the base-rate problem in intrusion detection (Axelsson, 2000). This matters because the paper\'s test set is 81.8% attacks.

## 8. Evaluation of the methodology of the base paper

### 8.1 Summary of the Methodology

The study compares three scenarios. Scenario A uses a keyword filter, Scenario B adds four SIEM rules, and Scenario C adds the OCSVM. The rules run over a 60-second window and flag keyword bursts, refusal spikes, token spikes and risky document sources. The OCSVM uses an RBF kernel (γ = 0.1, ν = 0.05) on seven features, including response entropy, refusal flag and latency. Both layers were tuned on 1,200 benign interactions. The test set holds 900 CySecBench attacks and 200 Alpaca benign prompts, so 81.8% of it is attacks.

### 8.2 Strengths

The design has real strengths. It treats the LLM gateway as a monitored SOC asset, which fits how security teams already work. All features come from the gateway, so it suits API-based deployments. The OCSVM needs no labelled attacks, and the three scenarios isolate each layer\'s effect. I recomputed the metrics from the paper\'s confusion matrices, and every value matches. The authors also state their limits in plain terms and give an eight-week rollout plan.

### 8.3 Weaknesses

(a) **Detection, not prevention.** Four of the seven OCSVM features exist after the model answers. To stop harm, the gateway must hold each response, which the paper never describes. Yet it claims a 58.7% cut in ASR.

(b) **Session detection is untested.** The test data are single prompts, and the paper does not say how it formed sessions.

(c) **Unrealistic test mix.** Attacks form 81.8% of the test set. At 1% prevalence, the paper\'s own figures give a precision of about 0.07.

(d) **Arithmetic error.** The paper says a false positive rate of 0.110 at 10,000 queries a day gives 110 false alerts a month. The correct figure is about 1,100 a day.

(e) **Unclear data source.** CySecBench (Wahréus et al., 2025) holds harmful questions grouped by domain, not the five injection types the paper names.

(f) **Weak benign data.** Just 200 benign test prompts come from one source, unlike the training data. A detector could then separate classes by topic.

(g) **Fusion contradicts its claim.** Section 4.3 says alerts need several layers to agree, but the fusion rules alert when any layer fires. The false positive rate rises from 0.030 to 0.110.

(h) **Scaling contradicts Figure 11.** Latency passes the figure\'s own 200 ms limit at about 150 to 175 requests per minute.

(i) **Thin statistics.** There are no confidence intervals, significance tests, repeated runs, feature tests or other detectors. The ROC curves in Figure 5 look drawn, not computed.

(j) **No fair comparison or evasion test.** Rival scores come from other studies, and no adaptive attack was tried (Tramèr et al., 2020).

(k) **One model, no field trial.** All tests use Phi-3 Mini, and the case for SOC value rests on design arguments alone.

### 8.4 Overall Judgement

The architecture is sound, but the methods do not yet support the paper\'s strongest claims. Its session, prevention, alert-burden and scaling claims each rest on missing tests, an error or a contradiction. The core idea of SOC integration still holds. The reported numbers, though, describe a stress test, not real operations. The results should be read as a proof of concept.

## 9. Implementation Approach of the study

The framework places a Phi-3 Mini Instruct gateway, with an OpenAI-compatible interface, at the centre of three layers. The interaction layer handles requests and responses, and the enrichment layer handles RAG retrieval and tools. The detection layer handles telemetry, SIEM rules, the OCSVM and alerts. HTTP middleware sends each interaction as JSON over TLS 1.3, with user identifiers hashed. Collection is passive, so teams can first run the detector in shadow mode.

The stack runs in containers. The gateway needs about 4 GB of GPU memory, and the SIEM cluster uses three nodes with 48 GB of RAM each. The authors put cloud costs at US\$400 to US\$600 per month, excluding licences and staff. They propose an eight-week rollout. It moves from shadow mode to rule-based blocking in week four, and to graded OCSVM blocking by week eight. For upkeep, they suggest drift checks each month and OCSVM retraining every three months.

## 10. Results obtained

::: {custom-style="Table Caption"}
**Table 10.1: Detection performance across scenarios (N = 1,100), as reported in the base paper**
:::

| Metric | A: Keyword | B: + SIEM rules | C: + OCSVM |
|---------|----|----|----|
| True positives | 486 | 567 | 729 |
| False positives | 6 | 14 | 22 |
| False negatives | 414 | 333 | 171 |
| True negatives | 194 | 186 | 178 |
| Precision | 0.988 | 0.976 | 0.971 |
| Recall | 0.540 | 0.630 | 0.810 |
| F1-score | 0.700 | 0.766 | 0.883 |
| False positive rate | 0.030 | 0.070 | 0.110 |
| ASR (%) | 46.0 | 37.0 | 19.0 |
| AUC-ROC | 0.724 | 0.782 | 0.864 |
| MTTD (s) | not reported | 4.1 | 2.3 |
| Accuracy (%) | 61.8 | 68.5 | 82.4 |

Table 10.1 shows the main results. Each layer raises recall, from 0.540 to 0.810, while precision stays above 0.97. The cost is a false positive rate that rises from 0.030 to 0.110. The keyword filter missed 414 attacks, of which 68% were role-play jailbreaks and 21% were indirect injections. The four rules added 81 true positives, with R2 contributing the most at 41. The OCSVM then added 162, or two-thirds of all gains over the baseline. Most of its own detections (74%) combined high response entropy with high latency. In a review of 30 missed attacks, the authors found two evasion patterns. Semantic mimicry phrases a harmful request as a technical question, while response normalisation asks for plain output, cutting entropy from about 4.8 to 2.1 bits.

## 11. The Study Findings

The authors draw seven findings:

(a) Each added layer improves detection, as recall climbs from 54.0% to 81.0%.

(b) The OCSVM adds the most, with two-thirds of the extra detections.

(c) Attacks show in model behaviour, such as high entropy and long processing time: \"what happens, not what is said.\"

(d) Rules catch repeated probing, while the OCSVM catches single odd interactions.

(e) SOC integration works without any change to the LLM.

(f) The false-alarm load is manageable, at about 3.7 false alerts per day for 10,000 queries.

(g) Semantic mimicry and response normalisation remain open problems for future work.

Section 8.3 qualifies three of these. Finding (f) rests on the arithmetic error in 8.3(d). Finding (b) depends on features that exist after the model answers, as 8.3(a) shows. The session part of finding (d) has no direct test, as 8.3(b) shows.

## 12. Your evaluation of how this study findings compares to the findings of existing related studies in the study domain

Several findings agree with earlier studies. Perez and Ribeiro (2022), Schulhoff et al. (2023) and Jain et al. (2023) all show that rephrased attacks beat simple filters. This matches the keyword filter\'s recall of 0.540. The semantic mimicry finding fits Wei et al. (2023) and Shen et al. (2024), who show that jailbreaks use personas and framing rather than keywords. Text classifiers such as PromptShield (Jacob et al., 2025) and Llama Guard (Inan et al., 2023) read such intent, which supports a semantic layer. Greshake et al. (2023) and Yi et al. (2025) also confirm that indirect injection is hard to stop. The idea of SOC integration matches guidance from Chan et al. (2024), CISA (2025), Nelson et al. (2025), Google (Gavish, 2025) and Microsoft (MSRC, 2025).

Other findings conflict with earlier studies. Axelsson (2000) showed that rare attacks make most alarms false, and the paper\'s own figures give a precision of about 0.07 at 1% prevalence. Alahmadi et al. (2022) found that such false alarms flood SOC analysts. Jacob et al. (2025) call for false positive rates near 0.1% to 1%, far below the paper\'s 0.110. Sommer and Paxson (2010) and Arp et al. (2022) warn that anomaly detectors can learn dataset quirks, a risk the small benign set raises. Last, the authors\' own error analysis shows that attackers can lower response entropy, so the behavioural signal is weaker than claimed.

Two claims cannot yet be compared with other work. Crescendo (Russinovich et al., 2025) and many-shot jailbreaking (Anil et al., 2024) confirm that multi-turn threats exist. But the base paper tests single prompts, so its session claim lacks evidence. Its claim to beat PromptShield, Prompt-G and Rebuff has no firm basis either. Liu et al. (2024) show that fair comparison needs one shared benchmark, and Xu et al. (2024) found no defence robust to all attacks.

In summary, the literature supports the paper\'s architecture but not the size of its gains. To my knowledge, no earlier peer-reviewed study links prompt injection detection to SIEM workflows in this way. Its performance figures, though, may shrink on real traffic, as the base-rate and anomaly detection studies predict.

## References

::: {custom-style="Bibliography"}
Alahmadi, B. A., Axon, L. and Martinovic, I. (2022). 99% false positives: A qualitative study of SOC analysts' perspectives on security alarms. In: *Proceedings of the 31st USENIX Security Symposium*, pp. 2783–2800.

Alshammari, A. A. and Alsaleh, O. I. (2026). Detecting prompt injection attacks in generative AI systems: A hybrid SIEM and one-class SVM framework. *Electronics*, 15, 2242. Available: https://doi.org/10.3390/electronics15112242

Anil, C., Durmus, E., Panickssery, N., Sharma, M. et al. (2024). Many-shot jailbreaking. In: *Advances in Neural Information Processing Systems 37*.

Arp, D., Quiring, E., Pendlebury, F., Warnecke, A., Pierazzi, F., Wressnegger, C., Cavallaro, L. and Rieck, K. (2022). Dos and don'ts of machine learning in computer security. In: *Proceedings of the 31st USENIX Security Symposium*, pp. 3971–3988.

Axelsson, S. (2000). The base-rate fallacy and the difficulty of intrusion detection. *ACM Transactions on Information and System Security*, 3(3), 186–205.

Chan, A., Ezell, C., Kaufmann, M., Wei, K., Hammond, L., Bradley, H., Bluemke, E., Rajkumar, N., Krueger, D., Kolt, N. et al. (2024). Visibility into AI agents. In: *Proceedings of the 2024 ACM Conference on Fairness, Accountability, and Transparency*, pp. 958–973.

Chao, P., Debenedetti, E., Robey, A., Andriushchenko, M., Croce, F., Sehwag, V., Dobriban, E., Flammarion, N., Pappas, G. J., Tramèr, F. et al. (2024). JailbreakBench: An open robustness benchmark for jailbreaking large language models. In: *Advances in Neural Information Processing Systems 37, Datasets and Benchmarks Track*.

Chen, S., Piet, J., Sitawarin, C. and Wagner, D. (2025). StruQ: Defending against prompt injection with structured queries. In: *Proceedings of the 34th USENIX Security Symposium*.

Chen, Y., Li, H., Sui, Y., He, Y., Liu, Y., Song, Y. and Hooi, B. (2025). Can indirect prompt injection attacks be detected and removed? In: *Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics*, pp. 18189–18206.

Cybersecurity and Infrastructure Security Agency (CISA) (2025). *Guidance for SIEM and SOAR Implementation*. Washington, DC: U.S. Department of Homeland Security.

European Union Agency for Cybersecurity (ENISA) (2020). *How to Set Up CSIRT and SOC: Good Practice Guide*. Brussels: ENISA.

Gavish, A. (2025). *Mitigating Prompt Injection Attacks with a Layered Defense Strategy*. Google Security Blog.

Geng, T., Xu, Z., Qu, Y. and Wong, W. E. (2026). Prompt injection attacks on large language models: A survey of attack methods, root causes, and defense strategies. *Computers, Materials & Continua*, 87, 4.

Giarimpampa, D., Meier, R., Bissyandé, T. F., Lenders, V. and Klein, J. (2025). Exploring the role of artificial intelligence in enhancing security operations: A systematic review. *ACM Computing Surveys*, 58, 1–38.

González-Granadillo, G., González-Zarzosa, S. and Diaz, R. (2021). Security information and event management (SIEM): Analysis, trends, and usage in critical infrastructures. *Sensors*, 21, 4759.

Greshake, K., Abdelnabi, S., Mishra, S., Endres, C., Holz, T. and Fritz, M. (2023). Not what you've signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection. In: *Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security*, pp. 79–90.

Huang, D., Shah, A., Araujo, A., Wagner, D. and Sitawarin, C. (2025). Stronger universal and transferable attacks by suppressing refusals. In: *Proceedings of NAACL 2025*, pp. 5850–5876.

Hung, K.-H., Ko, C.-Y., Rawat, A., Chung, I.-H., Hsu, W. H. and Chen, P.-Y. (2025). Attention Tracker: Detecting prompt injection attacks in LLMs. In: *Findings of the Association for Computational Linguistics: NAACL 2025*, pp. 2309–2322.

Inan, H., Upasani, K., Chi, J., Rungta, R., Iyer, K., Mao, Y. et al. (2023). *Llama Guard: LLM-based input-output safeguard for human-AI conversations*. arXiv preprint arXiv:2312.06674.

Jacob, D., Alzahrani, H., Hu, Z., Alomair, B. and Wagner, D. (2025). PromptShield: Deployable detection for prompt injection attacks. In: *Proceedings of the 15th ACM Conference on Data and Application Security and Privacy*, pp. 341–352.

Jaffal, N. O., Alkhanafseh, M. and Mohaisen, D. (2025). Large language models in cybersecurity: A survey of applications, vulnerabilities, and defense techniques. *AI*, 6, 216.

Jain, N., Schwarzschild, A., Wen, Y., Somepalli, G., Kirchenbauer, J., Chiang, P., Goldblum, M., Saha, A., Geiping, J. and Goldstein, T. (2023). *Baseline defenses for adversarial attacks against aligned language models*. arXiv preprint arXiv:2309.00614.

Liu, Y., Jia, Y., Geng, R., Jia, J. and Gong, N. Z. (2024). Formalizing and benchmarking prompt injection attacks and defenses. In: *Proceedings of the 33rd USENIX Security Symposium*, pp. 1831–1847.

Maderamitla, P. and Katragadda, S. R. (2026). Observability for LLM apps: What to log, privacy-safe telemetry, KPIs. *Frontiers in Computer Science and Artificial Intelligence*, 5, 10–14.

Microsoft Security Response Center (MSRC) (2025). *How Microsoft Defends Against Indirect Prompt Injection Attacks*. MSRC Blog.

Nelson, A., Rekhi, S., Scarfone, K. and Souppaya, M. (2025). *Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile* (NIST SP 800-61r3). Gaithersburg, MD: National Institute of Standards and Technology.

OWASP Foundation (2025). *LLM01: Prompt Injection – OWASP Top 10 for LLM Applications*. Available: https://genai.owasp.org/llmrisk/llm01-prompt-injection/

Perez, F. and Ribeiro, I. (2022). Ignore previous prompt: Attack techniques for language models. In: *NeurIPS ML Safety Workshop*. arXiv:2211.09527.

Pingua, B., Murmu, D., Kandpal, M., Rautaray, J., Mishra, P., Barik, R. K. and Saikia, M. J. (2024). Mitigating adversarial manipulation in LLMs: A prompt-based approach to counter jailbreak attacks (Prompt-G). *PeerJ Computer Science*, 10, e2374.

Protect AI (2024). *Rebuff: Prompt Injection Detector* (Version 0.1.1). GitHub repository.

Robey, A., Wong, E., Hassani, H. and Pappas, G. J. (2025). SmoothLLM: Defending large language models against jailbreaking attacks. *Transactions on Machine Learning Research*.

Russinovich, M., Salem, A. and Eldan, R. (2025). Great, now write an article about that: The Crescendo multi-turn LLM jailbreak attack. In: *Proceedings of the 34th USENIX Security Symposium*. arXiv:2404.01833.

Şaşal, S. and Can, Ö. (2025). Prompt injection attacks on large language models: Multi-model security analysis with categorized attack types. In: *Proceedings of the 17th International Joint Conference on Knowledge Discovery, Knowledge Engineering and Knowledge Management (KDIR)*, pp. 517–524.

Schölkopf, B., Platt, J. C., Shawe-Taylor, J., Smola, A. J. and Williamson, R. C. (2001). Estimating the support of a high-dimensional distribution. *Neural Computation*, 13(7), 1443–1471.

Schulhoff, S., Pinto, J., Khan, A., Bouchard, L.-F., Si, C., Anati, S., Tagliabue, V., Kost, A. L., Carnahan, C. and Boyd-Graber, J. (2023). Ignore this title and HackAPrompt: Exposing systemic vulnerabilities of LLMs through a global prompt hacking competition. In: *Proceedings of EMNLP 2023*, pp. 4945–4977.

Shen, X., Chen, Z., Backes, M., Shen, Y. and Zhang, Y. (2024). "Do Anything Now": Characterizing and evaluating in-the-wild jailbreak prompts on large language models. In: *Proceedings of the ACM SIGSAC Conference on Computer and Communications Security (CCS)*.

Shumailov, I., Shumaylov, Z., Zhao, Y., Papernot, N., Anderson, R. and Gal, Y. (2024). AI models collapse when trained on recursively generated data. *Nature*, 631, 755–759.

Sommer, R. and Paxson, V. (2010). Outside the closed world: On using machine learning for network intrusion detection. In: *Proceedings of the IEEE Symposium on Security and Privacy*, pp. 305–316.

Tramèr, F., Carlini, N., Brendel, W. and Madry, A. (2020). On adaptive attacks to adversarial example defenses. In: *Advances in Neural Information Processing Systems 33*.

Vassilev, A., Oprea, A., Fordyce, A., Anderson, H., Davies, X. and Hamin, M. (2025). *Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations* (NIST AI 100-2e2025). Gaithersburg, MD: National Institute of Standards and Technology.

Wahréus, J., Hussain, A. M. and Papadimitratos, P. (2025). *CySecBench: Generative AI-based cybersecurity-focused prompt dataset for benchmarking large language models*. arXiv preprint arXiv:2501.01335.

Wang, H., Li, H., Huang, M. and Sha, L. (2024). ASETF: A novel method for jailbreak attack on LLMs through translate suffix embeddings. In: *Proceedings of EMNLP 2024*, pp. 2697–2711.

Wei, A., Haghtalab, N. and Steinhardt, J. (2023). Jailbroken: How does LLM safety training fail? In: *Advances in Neural Information Processing Systems 36*.

Xu, Z., Liu, Y., Deng, G., Li, Y. and Picek, S. (2024). A comprehensive study of jailbreak attack versus defense for large language models. In: *Findings of the Association for Computational Linguistics: ACL 2024*, pp. 7432–7449.

Yi, J., Xie, Y., Zhu, B., Kiciman, E., Sun, G., Xie, X. and Wu, F. (2025). Benchmarking and defending against indirect prompt injection attacks on large language models. In: *Proceedings of the 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining*, pp. 1809–1820.
:::
