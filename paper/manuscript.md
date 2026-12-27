# 1. Introduction and research questions
Endpoint protection is no longer exclusively a question of whether a malicious executable can be identified before it runs. An enterprise may face an intrusion that uses legitimate software, a valid identity, or a cloud session without producing a recognizable malware file. At the same time, the vast majority of ordinary endpoint actions are legitimate. A detection system must therefore discriminate between security-relevant behavior and routine activity, preserve sufficient evidence for investigation, and support a proportionate response. These requirements motivate the transition from preventive endpoint controls toward endpoint detection and response (EDR) and extended detection and response (XDR).

The central thesis of this paper is that EDR and XDR improve the *information available for defensive decisions*, rather than guaranteeing improved detection accuracy in every environment. The practical value of new information depends on sensor coverage, event quality, analytic validity, response authorization and the capacity of the security operations center (SOC). A well-managed preventive platform may be more effective than a poorly operated XDR deployment. NIST's risk management and incident response guidance supports evaluating controls as parts of an organizational capability rather than as isolated products [1]–[3].

## Research questions
RQ1. Which changes in detection, telemetry and response distinguish AV, EPP, EDR, XDR and MDR, and where do their functions overlap?

RQ2. What evidence supports improved detection, investigation and cross-domain visibility, and what remains unproven?

RQ3. How do threat prevalence, correlated false alarms, retention and staffing constrain practical detection value?

RQ4. How can an enterprise compare products fairly, considering security outcomes, operational cost, performance, privacy and deployment feasibility?

RQ5. Which advances in AI-assisted analysis and cross-domain correlation are credible, and what safeguards should govern future automation?

## Scope and perspective
The unit of analysis is the enterprise detection-and-response capability, with Windows endpoints as the principal example and identity, network, email and cloud services as adjacent sources. The commissioning research brief describes professional exposure to ESET and Kaspersky, centralized endpoint administration, policy configuration and related defensive technologies. This perspective motivates attention to deployability and analyst workflows; it is not product-test evidence. No client outcomes, deployment statistics or personal achievements are inferred.

# 2. Research methodology and evidence hierarchy
This study uses a structured narrative review, comparative architecture analysis and deterministic sensitivity calculations. It is not a systematic review or a commercial-product benchmark. Searches combined endpoint security, EDR, provenance, XDR correlation, alert workload, malware-classification bias, enterprise testing and official guidance. Sources were selected for traceable provenance, relevance to a research question and an identifiable publication or documentation page. The review was conducted on 27 December 2026; historical studies are retained when methodologically informative. The available abstracts, institutional publication pages and official documentation support the claims cited; full-text extraction and formal risk-of-bias assessment were not completed for every paper.

@table Evidence type|Use in this study|Inference boundary
Peer-reviewed research|Mechanisms, observed problems, prototype results|Not an estimate for all products
Official guidance|Risk and incident-management principles|Not empirical efficacy
Vendor documentation|Feature and architecture descriptions|Not independent verification
Independent evaluations|Scenario-based assessment design|Not a universal detection rate
Analytical model|Transparent expected values and sensitivities|Not measured endpoint telemetry
Educational scenario|Explain defensive evidence and response|Not a real incident record
@end

## Analytical method
The capability comparison identifies what each architecture is designed to provide. The quantitative work varies prevalence, false-positive rate, cross-signal dependence, event volume and analyst handling time. Four CSV tables contain 53 deterministic parameter combinations, calculated with a short Python script. Figures derive from those outputs; no simulated malware, fabricated logs, commercial product runs or random data are used. All parameter values are illustrative assumptions, chosen to expose sensitivities, not estimated from a vendor.

A fair causal comparison would require the same endpoint population, time period, threat scenarios, baseline protections and outcome definitions, with the incremental layer as the principal difference. The available evidence does not meet that condition across AV, EDR and XDR. Therefore, the study distinguishes demonstrated research mechanisms from architectural expectations and refuses to assign a universal improvement percentage.

# 3. Evolution and technical foundations
Traditional antivirus (AV) detects malicious content using signatures and related classification mechanisms. Early signature approaches recognized known sequences of bytes; exact hashes are a particularly narrow indicator because even benign modification changes a file's digest. Generalized patterns can recognize a family of related artifacts. Static analysis considers a file without executing it, using attributes such as headers, imported functions, structure and byte statistics. Dynamic analysis observes behavior in a controlled environment. Heuristics combine characteristics that suggest maliciousness, but their interpretation depends on context. NIST's malware guidance provides a historical baseline for prevention and handling [3].

Endpoint Protection Platforms (EPP) broaden preventive capabilities through host policy controls, reputation, behavior monitoring, exploit protection and related functions. Modern AV and EPP are not exclusively signature based. The distinguishing question is not whether a product observes behavior, but whether it exposes durable, queryable evidence and a structured investigative and response workflow. EDR adds those capabilities; XDR links endpoint evidence with other security domains. Managed detection and response (MDR) changes who operates the capability rather than defining a specific detection algorithm.

@diagram Evolution of security capability|AV: identify and block malicious artifacts|EPP: layered preventive controls|EDR: retain, investigate and respond|XDR: correlate and respond across domains

## Detection as a decision process
A detector observes an object or event vector x and assigns a score s(x). An alert is raised when the score crosses a threshold or a rule is satisfied. Signature matches, statistical classifiers and analyst-defined behavior rules can all be described within this broad formulation. The threshold controls the trade-off between missed malicious cases and benign cases incorrectly escalated. It is possible to detect a behavior accurately yet misclassify its intent, because the event does not uniquely identify the underlying cause.

The layered architecture should preserve fast local prevention even if centralized investigation is unavailable. Centralized analysis adds context and longer-term reasoning, but its dependence on connectivity introduces delivery delay and availability constraints. The layers are complementary, not an inevitable replacement sequence.

# 4. EDR architecture and evidence quality
EDR generally combines an endpoint sensor, local controls, ingestion and storage, analytics, investigation interfaces, and a response channel. Endpoint agents observe selected operating-system events. Central services normalize and enrich the data with asset identity, time, user context and policy information. Detection logic evaluates individual events or relationships; the resulting alerts become the starting point for investigation rather than the sole evidence of an incident.

@diagram Conceptual endpoint evidence pipeline|Endpoint sensor: process, file, network|Ingestion: normalize, time and enrich|Analysis: rules, behavior and relationships|Analyst: validate, contain and recover

@table Evidence family|Defensive value|Key qualification
Process and execution|Context of application activity and relationships|May lack complete history or arguments
File and configuration|Identify unexpected changes to protected assets|Legitimate maintenance can look similar
Network connections|Link processes to communication activity|Encrypted traffic may limit content visibility
Identity and session|Associate activity with a user or service|Account identity does not prove human intent
Agent health|Detect collection gaps and stale devices|Health must be monitored independently
@end

Windows Sysmon provides an example of process, network and other event collection [4]. It is a telemetry source, not a full EDR product: it does not independently provide enterprise incident investigation, containment or detection assurance. Agent observations are shaped by OS support, event configuration, privileges, collection filters and availability. A report must distinguish absence of suspicious evidence from absence of sensor coverage.

## Response and investigation
Analysts need time-aligned evidence, case context and a way to distinguish supported conclusions from hypotheses. Actions may include restricting a device's network connectivity, stopping a confirmed harmful process, quarantining a file, or requesting additional evidence. Each action has prerequisites and potential business impact. For example, isolating a server that supports essential operations requires escalation and a recovery route; isolating the endpoint alone cannot invalidate a compromised cloud session. Authorization, audit trails and the ability to reverse mistaken actions are essential design properties.

# 5. XDR, correlation and the wider SOC
XDR is best understood as an integration and detection architecture rather than a single standardized implementation. It aims to connect security events that arise in different domains, such as an email alert, endpoint activity, an identity anomaly and cloud resource access, into a case with richer context. A native XDR offering typically integrates components from one ecosystem; open or hybrid architectures combine multiple providers using APIs, normalized schemas and connectors. Neither model guarantees high-quality correlation. Microsoft Defender XDR documents coordinated endpoint, identity, email and application protection [5] and describes how related alerts are grouped into incidents [6].

@diagram Conceptual cross-domain architecture|Endpoint + identity + email + cloud + network|Normalization: entity and time resolution|Correlation: related evidence and confidence|Incident: analyst decision and scoped response

The key technical problem is entity resolution: one device can have multiple identifiers, a user can have aliases, and cloud workloads may be ephemeral. Time zones, clock skew and delayed ingestion can create false sequences. Correct joins require stable identifiers where possible, explicit confidence and preserved original records. Correlation alone does not imply causation; independent corroboration, context and documented provenance improve the credibility of a case.

## XDR, SIEM and SOAR
Security information and event management (SIEM) supports broad log collection, search, retention and analytics across diverse systems. Security orchestration, automation and response (SOAR) coordinates actions and cases through playbooks and approvals. XDR can overlap with both, often emphasizing curated security-domain detections and incident context. These technologies are not mutually exclusive. Joint guidance on event logging recommends centralized, protected log storage and selective forwarding to analytic platforms [7]. A separate log archive can reduce dependence on any one analytics interface and preserve forensic evidence when operational requirements permit.

The design choice should reflect existing infrastructure. A homogeneous environment may benefit from integrated schema and simpler onboarding; heterogeneous enterprises may prioritize connector completeness, export rights, interoperability and portability. Evaluate collection latency, schema drift, licensing, API reliability, incident ownership and duplicated alerts. The relevant metric is the improvement in validated cases and decisions, not the number of connected products.

# 6. Comparative technical analysis
The matrix summarizes typical architectural roles, not vendor guarantees or product rankings. AV and EPP usually concentrate on prevention, whereas EDR adds investigation and response. XDR extends the context and response scope, subject to integrations. MDR is a service relationship and can use any of these underlying platforms.

@table Dimension|AV / EPP|EDR|XDR|MDR
Detection|Artifact / behavior; EPP adds layers|Behavior + retrospective queries|Multi-domain evidence|Depends on tools and service
Visibility|Local detections; EPP policy status|Queryable host activity|Host plus connected domains|Contract-defined access
Hunting|Limited or product-specific|Endpoint history and searches|Cross-domain investigation|Provider-led or shared
Containment|Block, quarantine; EPP policy|Device / process response|Coordinated scoped actions|Authority defined by SLA
Correlation|Mostly host or product|Within / across endpoints|Across security domains|Depends on platform
Automation|Local prevention|Response actions and workflows|Multi-domain playbooks|Provider procedures
Integration|Management / event export|API, SIEM, case integration|Native and/or external connectors|Reporting and escalation
Overhead|Scan and enforcement costs|Sensor, data and analyst costs|Additional ingestion and integration|Service cost and governance
Operational risk|Policy exclusions, stale agents|Alert fatigue, missing evidence|Bad joins, duplicated signals|Escalation and accountability
@end

## Interpreting the matrix
A feature may be technically available but disabled by policy, unsupported on a given OS, restricted by a licensing tier, or absent from an isolated network. Test the actual deployed configuration. A high level of endpoint visibility is valuable only when analysts can access and interpret the evidence in time. Preventive outcomes and investigation outcomes must be measured separately; an effective prevention event can eliminate the opportunity to observe a later behavior, which is why independent tests distinguish protection from detection phases.

MDR can help an organization without round-the-clock monitoring, but it does not transfer all security accountability. An agreement should define escalation timing, action authority, evidence access and handover responsibilities. A mature SOC may instead choose internal operations or a co-managed arrangement. The appropriate design depends on the threat model, availability requirements and existing expertise.

# 7. Related work: behavioral detection and provenance
Academic research provides mechanisms for moving from isolated indicators toward relationships among system events. HOLMES (2019) correlates suspicious information flows into compact representations of advanced intrusions [8]. Its contribution is an approach to connecting evidence; experimental outcomes under its selected scenarios do not establish the accuracy of unrelated commercial platforms.

RapSheet, described by Hassan, Bates and Marino (2020), organizes EDR alerts through tactical provenance graphs. Its evaluation in a small enterprise environment reported better prioritization of malicious graphs relative to false alarms and a maximum 87% reduction in long-term log-retention burden using a compact graph representation [9]. The figure is a prototype-specific result, not a general reduction guaranteed by EDR. Compact representations also create a design question: what evidence is lost, and can investigators still recover the original context when needed?

UNICORN uses graph summaries and anomaly detection to model host activity over time [10]. KAIROS extends provenance-oriented analysis using learned graph representations and reconstructs concise intrusion footprints [11]. These studies motivate the use of relational context, efficient retention and human-readable explanations. They are not equivalent to an end-to-end XDR product, and their evaluation datasets and operational conditions differ.

@table Study|Contribution|Evaluation boundary
HOLMES, 2019 [8]|Correlation of suspicious information flows|Selected APT scenarios
RapSheet, 2020 [9]|Alert-graph scoring and compact retention|Prototype in small enterprise
UNICORN, 2020 [10]|Long-term provenance anomaly detection|Study-specific benchmark conditions
KAIROS, 2024 [11]|Graph-learning and attack reconstruction|Benchmark datasets; not fleet pilot
Yang et al., 2024 [12]|Empirical SOC alert burden|One SOC, network alerts
@end

## Synthesis
A graph records entities and relationships rather than treating every event as independent. Such representation can help investigators navigate from a suspicious observation to related evidence and reduce repeated manual reconstruction. However, graphs inherit all collection errors; missing events can remove a crucial relationship, while common infrastructure can create misleading links. Practical designs require uncertainty-aware correlation, bounded storage, interpretable summaries and preservation of enough source evidence to audit important decisions.

# 8. Machine learning, AI and generalization
Supervised malware classification learns from labeled examples; unsupervised or semi-supervised approaches estimate normality or discover patterns without relying entirely on known attack labels. Static classifiers may use portable executable features, whereas behavioral models may aggregate events, sequences or graph relationships. Their outputs are evidence of similarity or anomalousness, not proof of malicious intent. Explainability is especially important when actions could disrupt business services.

The EMBER dataset contains extracted features from 1.1 million Windows PE files [13]. SOREL-20M expands the scale to nearly 20 million file records with derived features, labels and metadata [14]. Such datasets permit repeatable static classification studies but cannot establish the detection rate of a deployed EDR agent, since they do not contain the full operational context, telemetry pipeline or incident response outcomes. In particular, a balanced test set can substantially overstate the practical precision expected in a population where malicious cases are rare.

TESSERACT evaluated three Android malware classifiers on approximately 129,000 applications over a multi-year period and demonstrated how temporal and population-distribution biases can distort reported results [15]. Although its domain differs from Windows EDR, the methodological lesson transfers: avoid training on information from the future, separate related samples, and assess the intended operating distribution. A model should be evaluated prospectively with threshold calibration, drift monitoring and a documented retraining policy.

## AI as an analyst assistant
AI-assisted summarization and natural-language search can reduce the friction of interpreting many events. The system should link statements to evidence, show uncertainty and allow analysts to challenge unsupported assertions. Generative models may introduce inaccurate explanations, disclose sensitive information or interpret untrusted text as instructions. NIST's adversarial ML taxonomy [16] identifies classes of risks such as evasion, poisoning and privacy compromise. The response channel should therefore be bounded by least privilege, independent policy checks and human approval for consequential actions. AI assistance is a useful hypothesis for reducing workload, not evidence that analysts are unnecessary.

# 9. Published quantitative evidence
The strongest empirical observation for alert burden in this review comes from Yang et al. [12], whose 2024 study examined network alerts in a real security operations center over four years. It is not an EDR benchmark. It illustrates why alert count and alert accuracy should not be treated as interchangeable measures of security performance.

@table Observed quantity|Published value|Interpretation
Alert records|115 million|Scale of one SOC dataset
Daily alert range|24,000–134,000|Variation in triage demand
Alerts associated with true attacks|0.01%|Rare successful-compromise signal
Alerts associated with unsuccessful attempts|27%|Security-relevant but not successful compromise
Benign triggers|49%|Valid matches with legitimate explanations
Post-attack investigation|53 days, mean|Investigation can outlast initial detection
@end

Source: Yang et al., USENIX Security 2024 [12]. Categories are reported by the authors; no exhaustive partition or endpoint-specific extrapolation is inferred. The remaining fraction is not classified in this table. The study's historical ground truth included 227 successful attacks, 11 overlapping with the alert observation period; this small overlap limits broad generalization.

@table Other quantitative evidence|Reported scale / outcome|Boundary
RapSheet [9]|Up to 87% lower long-term log burden|Prototype-specific upper result
TESSERACT [15]|129,000 Android applications|Classification-bias study
EMBER [13]|1.1 million PE feature records|Static file classification
SOREL-20M [14]|Nearly 20 million file records|Static feature corpus
LANL [17]|1.648 billion events over 58 days|De-identified multi-source historical logs
@end

Independent evaluations add a different evidence type. AV-Comparatives' 2025 and 2026 EPR reports describe multistage enterprise scenarios and operational considerations [18], [19]. MITRE's 2026 enterprise evaluation distinguishes protection tests from detection tests in which protective blocking is disabled [20]. The public reports are useful for designing an evaluation, but proprietary test-result tables and scores are not reproduced here. Certification and published scenarios cannot substitute for a matched, local test or establish a universal rate of successful prevention.

# 10. Analytical results: the base-rate problem
Consider a fixed decision unit, such as a labeled candidate event in a defined evaluation population. Let p be its malicious prevalence, t the true-positive rate, f the false-positive rate, and N the number of units. Then expected true positives are Npt, false positives N(1−p)f, and false negatives Np(1−t). The positive predictive value (precision) follows directly from Bayes' rule:

@equation Precision = (p × t) / [p × t + (1 − p) × f]

@image precision.png|Figure 1. Analytical sensitivity of precision to the false-positive rate and prevalence, with true-positive rate fixed at 95%. Source: original deterministic model, not product data.

@table Malicious prevalence|FPR|Expected TP / million|Expected FP / million|Precision
0.1%|1%|950|9,990|8.68%
0.1%|0.1%|950|999|48.74%
0.1%|0.01%|950|99.9|90.48%
0.01%|0.1%|95|999.9|8.68%
@end

The model illustrates that even a high sensitivity can coexist with low precision. At prevalence 0.1% and false-positive rate 1%, roughly 91% of raised alerts would be false positives under the stated binary model. Reducing the false-positive rate by one order of magnitude changes workload dramatically without altering sensitivity. Achieving 90% precision at p=0.001 and t=0.95 requires f at or below approximately 0.0106%. This is a mathematical condition, not a proposed universal product threshold.

In practice, labels may be uncertain and events within one incident are dependent. Benign triggers, unsuccessful attempts and successful compromise should be tracked separately. The model should be applied only to a consistently defined population, not to a mixture of per-file, per-event and per-incident rates. For this reason the empirical SOC observations on the previous page are not inserted as model inputs.

# 11. Analytical results: correlation and dependence
XDR often combines weak signals into a stronger case. Under an illustrative two-signal AND rule, if each benign signal has marginal false-positive probability q and the Bernoulli correlation is rho, the joint false-positive probability is:

@equation P(A and B | benign) = q² + rho × q × (1 − q)

@image correlation.png|Figure 2. Joint false-positive probability as dependence between benign signals increases. Source: original model; equal benign marginal rates are assumed.

@table Benign marginal FPR (each)|Benign correlation|Joint FPR|Precision at p=0.1%
1%|0|0.010%|89.02%
1%|0.1|0.109%|42.66%
1%|0.5|0.505%|13.84%
1%|1|1.000%|7.50%
@end

The table assumes independent malicious detections with sensitivity 90% each, yielding joint sensitivity 81%. At zero benign correlation the second signal sharply reduces expected false positives; at perfect benign correlation it adds no filtering benefit. This is an illustration, not a measured dependence structure. A common benign cause can produce similar evidence in endpoint, identity and network systems, invalidating naive independence assumptions. Conversely, genuinely complementary sources can supply useful independent evidence.

The AND rule also sacrifices sensitivity relative to a single 90% detector. An OR rule would improve sensitivity under independence to 99% but increase benign false positives. Real XDR systems use richer inference, grouping and scoring rather than this simple rule. The design implication is to validate joint distributions and missing-source behavior instead of multiplying confidence scores mechanically. Analysts should see the origin of each signal and whether several alerts derive from the same underlying event.

# 12. Analytical results: telemetry and analyst capacity
For H endpoints, average event rate r per second, and average event size b bytes, daily raw telemetry in decimal gigabytes is H × r × b × 86,400 / 10^9. This estimates uncompressed payloads only. It excludes indexes, replication, protocol overhead, backups and collection loss. Compression can reduce stored bytes; indexing and replication can increase them. Actual values must be measured on representative systems.

@image telemetry.png|Figure 3. Raw 30-day telemetry storage versus average event rate, assuming 400 bytes per event. Source: original model.

@table Endpoints|Events/s per host|Raw GB/day|Raw TB/30 days
500|2|34.56|1.037
5,000|0.5|86.40|2.592
5,000|2|345.60|10.368
5,000|10|1,728.00|51.840
20,000|2|1,382.40|41.472
@end

Analyst labor is another capacity constraint. If A alerts arrive daily, each requires m minutes of triage, and an analyst has h productive hours per day, the idealized staffing requirement is ceil(A × m / (60 × h)). At 600 alerts/day, 8 minutes/alert and 6 productive hours/person, the model yields 80 work-hours and 14 analyst-day equivalents. At 3 minutes it yields 30 work-hours and 5 equivalents. These estimates omit response, supervision, handoffs, leave, surge demand and 24/7 shift coverage. They are not recommended headcounts.

A queue can grow when incoming work exceeds service capacity. Lowering the number of redundant alerts or shortening investigation with trustworthy context may be more consequential than adding raw detections. However, suppressing legitimate signals can increase missed incidents. Evaluate backlog age, escalation accuracy and sampled dismissed cases together. Storage and labor models thus explain why more telemetry may yield diminishing operational returns.

# 13. Vendor case studies: ESET and Kaspersky
The two vendors illustrate how prevention and detection-response capabilities coexist within established enterprise product families. This comparison uses documentation, not hands-on evaluations. Versions below identify the referenced documentation where available; they are not claims about the installed or newest build.

@table Layer|ESET|Kaspersky
Endpoint protection|Endpoint Security 13 [21]|Endpoint Security; Behavior Detection [24]
Central management|ESET PROTECT [21]|Open Single Management Platform [25]
Behavioral defense|HIPS / Ransomware Shield [22]|Behavior Detection; Remediation Engine [24], [26]
EDR and investigation|ESET Inspect capabilities consolidating into PROTECT [23]|Kaspersky Next EDR Expert [25]
Response and export|Incident investigation, response; migration of integrations [23]|Isolation, evidence collection, response and export [25]
Critical dependency|Connector support, eligibility, migration and policies|Compatible components, deployment, policy and jurisdiction
@end

ESET Endpoint Security 13 documents layered detection and centralized policy management through ESET PROTECT [21]. Ransomware Shield is a host intrusion prevention feature; its audit setting reports detections without blocking them [22]. That distinction is particularly important when comparing policy outcomes. ESET's late-2026 consolidation documentation describes moving Inspect detection and response functions into PROTECT/OpenXDR, along with connector and integration migration considerations [23]. A migration assessment should confirm supported agent versions, access permissions, API transitions and continuity of event export.

Kaspersky documents behavior monitoring and remediation as endpoint-protection components [24], [26]. Next EDR Expert is positioned for investigation, response and enterprise integrations [25]. Documented rollback is limited to supported activities; it must not be interpreted as recovery from every form of ransomware or as a replacement for independently protected backups. Confirm supported OS versions, response permissions, data-processing arrangements and whether the precise features are included in the intended deployment.

Procurement must consider more than features. The U.S. BIS 2024 determination prohibits Kaspersky provision of covered products and services to U.S. customers or U.S. persons [27]. The exact applicable obligations require jurisdiction-specific review. It is a supply-chain and legal constraint, not a measurement of malware-detection quality. The study does not identify a winner or recommend a vendor based on its documented feature list.

# 14. Defensive scenarios: ransomware and fileless threats
These are conceptual detection cases, not attack instructions or results of a product test. They compare how different architectures could contribute to detection, investigation and response. MITRE ATT&CK technique identifiers serve as a common vocabulary [28], [29]. The presence of a mapped technique does not establish that a deployed product detects it reliably.

## Ransomware (ATT&CK T1486)
The security objective is to prevent unauthorized loss of data availability and associated extortion. A conventional AV engine may recognize malicious content, while EPP can also use behavioral prevention. EDR can provide evidence of which processes and files were affected and how activity evolved, supporting scope determination and containment decisions. XDR can link endpoint findings with identity, file-service and other enterprise security evidence, improving the assessment of impacted assets. An encryption-related observation can have legitimate causes, so business context remains essential. Detection after the onset of damage does not restore affected information. Offline or immutable backups, tested restoration, segmentation and least privilege remain indispensable. The joint CISA ransomware guidance emphasizes prevention, response and recovery [30].

## Fileless and living-off-the-land activity (T1059)
The defensive problem is ambiguous use of legitimate interpreters and administrative software. AV/EPP can still identify known malicious scripts or suspicious runtime behavior; fileless does not mean invisible or guaranteed to avoid prevention. EDR supplies historical execution and related activity where telemetry is enabled. XDR can contribute identity context, service activity and independent evidence that an action is inconsistent with its approved purpose. Routine administration produces many of the same categories of observations, making validation against role and change records important. Joint event-logging guidance specifically addresses the difficulty of distinguishing legitimate system-tool usage from harmful activity [7].

@table Capability|Ransomware investigation|Fileless investigation
AV / EPP|Prevention and detection where controls apply|Script and behavior protection where supported
EDR|Host scope and related event history|Execution context and retrospective analysis
XDR|Broader affected identities and assets|Corroboration across domains
Remaining controls|Backups, restoration, segmentation|Least privilege, application control, audit integrity
@end

# 15. Defensive scenarios: credentials, APTs and insiders
## Credential compromise (ATT&CK T1003 and T1078)
The security objective is to protect authentication material and prevent unauthorized account use. A preventive endpoint product may recognize known credential-theft malware or enforce supported process protections. EDR can help establish whether endpoint security-relevant activity occurred; XDR can add authentication records, identity risk signals and cloud-session evidence. Some account abuse occurs entirely within services beyond the endpoint sensor's scope. Response may require credential rotation, session revocation and identity-side access controls, not just host containment. Authentication anomalies also occur during normal travel, maintenance and service-account use; analysts must validate context rather than equating unusual activity with compromise.

## Advanced persistent threats (APT)
APT is a campaign-level description, not a single malware family or ATT&CK technique. A preventive control can stop portions of an intrusion, while endpoint history can assist reconstruction of longer-lived suspicious activity. Cross-domain evidence can help identify related incidents involving multiple services. Research on provenance [8]–[11] supports this contextual approach but shows why durable evidence and useful summaries are important. Coverage remains contingent on sensor health, scope, retention and the presence of observable evidence. Organizations should assess multiple ATT&CK tactics relevant to their risk profile rather than assuming an isolated technique represents an entire campaign.

## Insider risk and unauthorized data movement (T1005; T1567)
A malicious insider and an authorized employee may use the same tools and access the same systems. Endpoint controls can enforce local restrictions and collect relevant activity; EDR provides investigation context; XDR may correlate identity, application and data-related evidence. DLP and data governance provide complementary controls, particularly for content and destination policy. ATT&CK mappings describe comparable adversarial behavior, not a diagnosis of employee intent. A decision with disciplinary consequences needs verified evidence, authorization, legal review where appropriate, and procedural fairness. Monitoring must be proportionate and limited to legitimate security purposes.

These scenarios highlight a common boundary: telemetry increases available evidence but cannot always resolve intent. No product should be credited with a guaranteed detection or prevention outcome from a scenario description alone.

# 16. Datasets and experimental feasibility
Public research datasets answer different questions. A file corpus permits classification evaluation, while historical event logs permit event association and workload research. Neither by itself reproduces commercial EDR/XDR operations. The selected sources are documented below; no dataset was downloaded or processed for this paper.

@table Dataset|Scale and data|Labels / access|Suitability and caveat
EMBER 2017 [13]|1.1M PE feature records|300k unlabeled in training; public research release|Static classification only; older collection
SOREL-20M [14], [31]|Nearly 20M file records; features and metadata|Research labels, tags; public AWS source with terms|Static ML; substantial storage and compute
LANL [17]|58 days; ~12 GB compressed; 1.648B events|De-identified logs, red-team labels; source requests use details|Cross-source analysis; dated, incomplete attack ground truth
@end

EMBER's original split contains 900,000 training records and 200,000 test records, with the unlabeled portion in training [13]. SOREL-20M includes derived features and a separate binary component; this study recommends feature-only research, not downloading malware binaries. Its repository and registry describe access and processing [31]. LANL combines authentication, process, DNS, network-flow and red-team records [17]; it supports correlation research but does not represent modern cloud identity or a commercial detection engine. The LANL source releases its dataset under a broad public-domain-style waiver. Review the separate terms of other datasets before redistribution; no external data is bundled here.

## Environment constraints and proposed validation
The supplied environment is Windows 11 Enterprise with 16 GB RAM and a Kali VM allocated 5 GB RAM, two virtual CPUs and 100 GB storage. A full-scale SOREL or LANL pipeline may exceed practical memory or disk budgets, especially after decompression. A future authorized pilot could use small feature-only subsets or approved benign logs, with data split by time and a clearly stated ground-truth scheme. Sysmon [4] can provide benign Windows telemetry, but evaluating a commercial platform requires licenses, agents, policies and authorized infrastructure. None was accessible here. No claim about measured CPU, RAM, latency, or vendor performance is made. The completed calculation script uses only numeric assumptions, takes no external endpoint input and requires Python and Matplotlib.

# 17. Enterprise evaluation and operational design
A procurement pilot should measure the incremental benefit over the current control baseline, including prevention, alert quality, investigative completeness, response effectiveness and operational cost. It must include representative benign workloads and protected asset classes. Compare configurations only after agreeing on scope, versions, policy settings, connectivity, coverage, evaluation time and ground truth. The MITRE and AV-Comparatives evaluation designs provide examples of separating different outcome dimensions [18]–[20].

@table Metric|Definition and interpretation
Recall / sensitivity|TP / (TP + FN); malicious decision units detected
False-positive rate|FP / (FP + TN); benign units incorrectly alerted
Precision|TP / (TP + FP); alerts truly positive under the label definition
F1 score|2 × precision × recall / (precision + recall); report both components too
Time to detect|Elapsed time from defined incident start to validated detection; report median and p95
Time to contain|Elapsed time from detection to verified containment; define start and end
Investigation efficiency|Analyst minutes per validated case, evidence completeness and reopen rate
Coverage and health|Healthy in-scope assets / eligible assets; technique checks separately
Resource impact|CPU, RAM, I/O, network and application latency under matched workload
@end

Use scenario-level denominators for incident prevention and event-level denominators for event detection, without mixing them. Include confidence intervals and censored times where suitable. A zero observed false-positive count is not proof of zero population risk: with n independent benign trials, the approximate 95% upper bound is 3/n. For 3,000 benign trials, that is 0.1%. Dependence reduces the effective sample size. Report the test's power and repeated-measure design, not just point estimates.

A staged rollout should inventory assets, validate agent health, test policies with a representative group, define response authority, and rehearse rollback. Pilot CPU and latency under matched workloads, assess disconnected endpoints and verify telemetry continuity. Track observed improvements against risk and costs rather than treating a vendor-defined coverage score as the only procurement criterion.

# 18. Governance, privacy and security operations
NIST CSF 2.0 groups outcomes into Govern, Identify, Protect, Detect, Respond and Recover [1]. NIST SP 800-61 Revision 3, published in 2025, supersedes Revision 2 and embeds incident response in that broader risk-management context [2]. This study uses Revision 3 rather than treating the 2012 guide as current. The framework provides a way to connect technical endpoint capabilities to accountability and resilience.

@table CSF function|Endpoint-security application
Govern|Assign ownership, response authority, supplier risk and privacy policy
Identify|Inventory assets, prioritize critical services and model threat exposure
Protect|Apply preventive policy, updates, access controls and backups
Detect|Monitor telemetry quality, review alerts and validate coverage
Respond|Investigate, coordinate actions, document decisions and notify as required
Recover|Restore services, validate integrity and improve controls
@end

The SOC should maintain an incident owner and separate unvalidated alerts from confirmed incidents. Enrichment adds asset criticality, user role and relevant change context. Investigation should preserve evidence and uncertainty. Response actions should be scoped to affected assets, proportionate to the validated risk and audited. SOAR can automate low-risk enrichment, duplicate grouping and case routing; more consequential actions need policy checks, approvals and a tested recovery process.

Endpoint collection can expose usernames, file paths, command arguments and sensitive work activity. Security purposes and retention periods should be explicit. Apply data minimization, role-based access, encryption, segregated storage, controlled export and audit trails. Jurisdiction, workforce policy and contractual obligations may constrain monitoring, cross-border transfer and investigation. Consult qualified local specialists for binding requirements. More retention is not automatically better if it increases exposure or violates legitimate privacy expectations. The correct policy balances forensic need, threat model, business requirements and data protection.

ENISA's 2025 threat landscape provides broader European context for threats and risk prioritization [32]; it is not used here as a source of endpoint-product performance. Regional threat reporting informs the choice of scenarios but should not substitute for an organization's own risk inventory.

# 19. Discussion, future directions and conclusion
The research questions can now be answered with explicit confidence boundaries. RQ1: AV and EPP focus on prevention while EDR adds durable host investigation and response; XDR broadens connected security context; MDR is a service model. These distinctions concern capabilities and workflows, not absolute boundaries. RQ2: research prototypes demonstrate the feasibility of relational detection and efficient context representation; official documentation demonstrates the existence of integrated product functions. Neither establishes a universal causal improvement over preventive products. RQ3: the quantitative model shows why low threat prevalence, correlated benign signals and processing capacity can sharply constrain practical value. RQ4: a credible comparison requires matched deployments and separately measured prevention, detection, response, cost and coverage outcomes.

## RQ5: future of endpoint detection
Existing integrated platforms already correlate security domains and automate selected response tasks. Emerging directions include graph-based reasoning, identity-aware analytics, better normalization, and AI-assisted evidence summarization. Promising research should evaluate whether such systems reduce validated case handling time while preserving sensitivity and evidence traceability. Fully autonomous high-impact response remains a risk-sensitive research direction; authorization, reversibility, adversarial resilience and reliable uncertainty estimation are prerequisites. Privacy-aware collection and minimization deserve the same engineering attention as model accuracy.

## Limitations and future work
The review is targeted rather than exhaustive. It uses public abstracts, source descriptions and official documentation, not all full texts; no formal meta-analysis, licensed-product benchmark, raw dataset ingestion or endpoint instrumentation was performed. The 53 calculations are exact conditional expected values under assumed inputs, not observations and not evidence of causal commercial-product performance. The next research step is a matched, authorized pilot with benign baseline activity and independently labeled incidents, measuring incremental detection, response latency and analyst workload. A second study could examine correlation precision with time-separated, multi-domain data and explicitly estimated dependence.

## Conclusion
EDR and XDR represent meaningful advances in defensive visibility and response capability. Their measurable security advantage is conditional on the threats, available evidence and quality of implementation. The appropriate conclusion is neither that antivirus is obsolete nor that XDR is intrinsically superior: effective enterprise protection combines strong prevention, trustworthy telemetry, validated analytics, governed response, recovery capability and skilled human judgment. An organization should buy and operate a demonstrable security outcome, not simply a newer product category.
