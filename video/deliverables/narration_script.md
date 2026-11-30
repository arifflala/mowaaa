# Narration script (timed)

Times are positions in the 20:00 edit. Voices are synthetic guide tracks; each presenter can re-record their beats (same file names in `assets/voice/`) and re-run `tools/build.py`.


## S1 · Introduction — ARIF FIRDAUS BIN MOSLIM (Horizon Scanning · Internal Audit)

- **00:07.90** `h1` — Four point nine hours. That is how long one land health assessment used to take at TNB, from the desk, to the field, to the final report.
- **00:18.30** `h2` — Today, the same assessment takes less than one hour.
- **00:21.65** `h3` — So what changed? And what should change next?
- **00:31.62** `i1` — Welcome to our video presentation for BTM532, Management of Digital Transformation. Our topic is Digital Transformation in Land Data Collection, a case study of TNB Land Management, under LMU-PSD.
- **00:50.16** `i2` — Tenaga Nasional Berhad manages a very large portfolio of land and buildings across Malaysia. This land carries power stations, substations, and transmission lines, the infrastructure that keeps the country's electricity flowing.
- **01:07.42** `i3` — To protect these assets, TNB carries out a Land Health Assessment, or LHA. It is an on-ground inspection that confirms whether anyone is illegally occupying, using, or developing land that belongs to TNB, or land reserved for its infrastructure.
- **01:26.92** `i4` — Good decisions about land depend on good land data. If the data is late, incomplete, or inaccurate, encroachment can go unnoticed, and enforcement becomes harder.
- **01:39.34** `i5` — In this video, we study how LMU-PSD moved land data collection from paper to a digital, GIS-based workflow, using two systems: MoWA, the Mobile and Web Application, and SmartView.
- **01:54.42** `i6` — We use the HINGE approach: Horizon Scanning, Internal Audit, New Model Generation, Gap Analysis, and Evaluation of Options. Two presenters, five stages. Let's begin.

## S2 · Horizon Scanning — ARIF FIRDAUS BIN MOSLIM (Horizon Scanning · Internal Audit)

- **02:10.73** `hs1` — Horizon Scanning looks outward. It asks which external forces are pushing an organisation to change the way it works.
- **02:18.94** `hs2` — The first force is the demand for accurate land information. Land disputes, development pressure, and regulatory compliance all require evidence that is precise, current, and easy to verify.
- **02:32.72** `hs3` — The second force is geospatial technology. Geographic Information Systems, or GIS, allow every land parcel to be stored as a digital boundary, layered with cadastral maps, satellite images, and asset records, all in one place.
- **02:49.89** `hs4` — The third force is mobile technology. Today, a field officer can carry the map, the checklist, and the camera in a single tablet, and satellite positioning ties every observation to an exact location.
- **03:04.78** `hs5` — The fourth force is digital documentation. Paper files can be lost, damaged, or hard to share. Digital records are time-stamped, searchable, and can be reviewed by many people at once.
- **03:18.54** `hs6` — The fifth force is data integration. When field data flows directly into a central database, the organisation works from a single source of truth, instead of many separate spreadsheets.
- **03:31.55** `hs7` — Together, these forces point to one goal: operational efficiency. Doing the same work faster, with fewer errors, and with less waste.
- **03:41.84** `hs8` — Now, compare this with how LHA was carried out before. Under the previous method, sites were listed from a master list, and work packages were assigned using Excel.
- **03:53.79** `hs9` — Officers printed land grants and GIS maps, keyed coordinates manually into navigation apps, and filled in checklists. Later, maps, titles, checklists, and photos were compiled by hand into a report in Word or PDF.
- **04:11.25** `hs10` — According to LMU-PSD's own project briefing, this created five implications: a time-consuming process, low productivity, waste in paper, printing, and man-hours, weak data integrity and process monitoring, and lower job satisfaction.
- **04:30.33** `q1a` — Let's pause for a quick knowledge check. What is the biggest challenge in traditional land data collection? Take a moment to think.
- **04:43.80** `q1b` — The answer is B. Slow, manual, paper-based work that weakens data integrity.

## S3 · Internal Audit · Current Workflow — ARIF FIRDAUS BIN MOSLIM (Horizon Scanning · Internal Audit)

- **04:54.23** `ia1` — Next, the Internal Audit looks inside the organisation. What is the workflow today, who does what, and which tools are used?
- **05:03.44** `ia2` — LHA at LMU-PSD can be described in six stages: planning and preparation, site inspection, data collection, data verification, reporting, and data management.
- **05:16.61** `ia3` — Stage one, planning and preparation. In a desktop study, the team works from a controlled master list for LHA nationwide, checks locations and documents against TNB GIS, and assigns work packages to field crews.
- **05:34.20** `ia4` — The team also checks GIS layers, cadastral maps, and satellite or drone imagery, then prepares a cost-effective route plan to reach each parcel.
- **05:45.59** `ia5` — Stage two, site inspection. Field crews navigate to TNB land, and physically inspect each parcel against a checklist.
- **05:55.17** `ia6` — Stage three, data collection. Officers record locations and capture photos, drone images, or videos of any suspected encroachment. If necessary, they also interview nearby occupants or communities.
- **06:11.08** `ia7` — Stage four, data verification. A quality control process checks that every LHA outcome follows TNB's standard, and identifies gaps for improvement.
- **06:23.18** `ia8` — Stage five, reporting. Findings, including maps, photos, and checklists, are finalised into a report based on a pre-defined template.
- **06:33.80** `ia9` — And stage six, data management. Results are visualised in a dashboard for summary reporting, live updates, and monitoring.
- **06:43.63** `ia10` — In terms of roles, the workflow involves office users who assign and review work, field crews who collect data on site, and reviewers who carry out quality assurance.
- **06:56.00** `ia11` — The audit shows a clear strength. Since MoWA was introduced, most of these stages are already digital. But it also tells us where to look next: how well the systems connect, how data is checked, and how ready people are to use them.

## S4 · Internal Audit · Existing Digital Systems — ARIF FIRDAUS BIN MOSLIM (Horizon Scanning · Internal Audit)

- **07:15.10** `es1` — Let's look at the two digital systems selected for this case study.
- **07:19.81** `es2` — The first is LMU-MoWA, the Mobile and Web Application. It was developed with Esri technology, and runs on ArcGIS Server, connected to TNB's existing spatial database.
- **07:35.13** `es3` — The web application is used in the office. Its dashboard gives a visual summary of LHA progress and performance.
- **07:43.57** `es4` — Users can select, query, assign, and review work packages, and allocate new packages to field crews.
- **07:51.51** `es5` — It also manages user accounts and access, and generates reports automatically, using standard templates.
- **07:59.87** `es6` — The mobile application is used in the field. It shows TNB land as a GIS map, with each assigned parcel clearly outlined.
- **08:09.77** `es7` — A navigation feature helps the field crew reach the site, and a digital checklist replaces the paper form during the assessment. An audit trail also records each user's log-in history.
- **08:23.26** `es8` — According to the project briefing, the mobile forms can also work offline, and synchronise when the connection returns. That matters for rural substations and transmission corridors.
- **08:36.12** `es9` — The second system is SmartView. In the LMU-MoWA architecture, SmartView, also called Lite Editor, sits on the Smallworld side of TNB's GIS core. LHA report details from MoWA are passed downstream and updated in the GIS core, where they can be viewed and referenced from the office.
- **08:59.53** `es10` — We do not have verified screenshots of SmartView, so it is shown here only as a labelled conceptual illustration, and we make no claims beyond its role in this architecture.
- **09:12.53** `es11` — So what has MoWA achieved? LMU-PSD's briefing reports an overall eighty-three percent reduction in end-to-end process time, from about four point nine hours to zero point eight four hours per assessment.
- **09:28.88** `es12` — It also reports a zero printing policy that saved more than two hundred and twelve thousand pages across 2024 and 2025, and an increase from around two thousand five hundred to seven thousand parcels assessed per year. These are the organisation's own figures, presented as reported.
- **09:51.03** `q2a` — Time for knowledge check number two. Which digital systems are selected in this TNB case study?
- **10:02.67** `q2b` — The answer is C. MoWA, the Mobile and Web Application, and SmartView.

## S5 · New Model Generation · LMU-MoWA 2.0 — HAZRIN ASHWAD BIN HAWARI (New Model · Gap Analysis · Evaluation)

- **10:12.35** `n1` — Thank you, Arif. I am Hazrin, and I will present New Model Generation: what LMU-MoWA could do next. We call this proposed model LMU-MoWA 2.0.
- **10:25.46** `n2` — First, what already exists. According to LMU-PSD's briefing, LMU-MoWA already supports digital forms and checklists, GPS and geo-tagged data, integration with TNB's GIS database, offline data collection, automatic reports, work package assignment with QAQC, dashboards, and route planning with navigation.
- **10:48.55** `n3` — These are existing capabilities, not new ideas. So each of our three proposals builds on one existing function, and asks how it could become smarter.
- **10:59.18** `n4` — Enhancement one: risk-based inspection prioritisation. Today, work packages are assigned digitally. It is proposed that each parcel also receives a risk score, based on historical inspection records, its location, and other available risk indicators.
- **11:17.58** `n5` — Higher-risk parcels would be inspected first. This could help supervisors place limited field crews where problems are most likely.
- **11:27.12** `n6` — Enhancement two: automated multi-site route optimisation. The current system already helps field crews decide the order of sites, based on distance and time. That is basic route planning.
- **11:40.49** `n7` — The proposed optimiser would plan across many sites and several crews at once, considering travel distance, inspection priority, and available field resources. It answers a bigger question: which crew visits which site, and when.
- **11:56.40** `n8` — Enhancement three: automated data validation and alerts. LMU-MoWA already has digital checklists and a QAQC review. It is proposed that records are checked automatically before submission.
- **12:10.41** `n9` — The app could flag missing information, a location outside the parcel boundary, incomplete photo evidence, and exceptional cases that need further review.
- **12:21.76** `n10` — This would support the existing QAQC process, not replace it. Reviewers would still verify every finding and make the final decision. Automation simply helps them focus on the cases that matter.

## S6 · New Model · LMU-MoWA 2.0 Workflow — HAZRIN ASHWAD BIN HAWARI (New Model · Gap Analysis · Evaluation)

- **12:37.76** `w1` — Here is how LMU-MoWA 2.0 could work, step by step.
- **12:43.12** `w2` — One: historical records and risk indicators produce a risk score for each parcel.
- **12:49.17** `w3` — Two: the supervisor reviews the priorities, and assigns work packages, as today.
- **12:55.11** `w4` — Three: the optimiser plans routes across crews, with high-risk parcels first.
- **13:00.50** `w5` — Four: crews collect data with the existing checklist, GPS, and photos, online or offline.
- **13:07.69** `w6` — Five: automated validation checks each record. Problems return to the officer, and exceptions raise an alert.
- **13:15.70** `w7` — Six: QAQC reviewers verify the results, as they do today.
- **13:20.19** `w8` — Seven: reports are generated automatically, and the dashboard shows progress and alerts.
- **13:26.46** `w9` — And eight: new results feed back into the risk model, so priorities could improve over time.

## S7 · Gap Analysis — HAZRIN ASHWAD BIN HAWARI (New Model · Gap Analysis · Evaluation)

- **13:35.92** `g1` — Next, the Gap Analysis. It compares the current LMU-MoWA with the proposed LMU-MoWA 2.0, using the three dimensions in the guideline, data, people, and skills, plus the effect on workflow.
- **13:51.84** `g2` — One note first. Our sources do not confirm specific weaknesses in the current system. So these gaps are improvement opportunities, which would need further assessment with LMU-PSD.
- **14:05.14** `g3` — Gap one: from digital work assignment to risk-based prioritisation. It needs consistent historical records and governed risk indicators. Supervisors must review the scores, not follow them blindly, and need basic data literacy. Assignment would become priority-based, benefiting supervisors and management.
- **14:26.96** `g4` — Gap two: from route planning to multi-site optimisation. It needs accurate parcel locations, road access, and crew availability data. Coordinators and crews must agree how routes are adjusted on the ground, and learn to read and override suggestions. Field crews and coordinators would benefit.
- **14:48.36** `g5` — Gap three: from digital checklists and QAQC to automated validation and alerts. Validation rules must be integrated with the checklist and GIS boundaries. QAQC reviewers remain the final decision-makers, and crews need training to respond to validation messages. Errors could be fixed on site, benefiting crews, reviewers, and supervisors.
- **15:11.92** `g6` — Closing these gaps may require development effort, data clean-up, updated operating procedures, and training time. Key risks include poor data quality, low user acceptance, too many false alerts, and extra workload during the transition.
- **15:29.11** `ga11` — So, does LMU-MoWA facilitate work effectiveness? Based on the organisation's reported results, yes. And those who benefit include field crews, supervisors, quality reviewers, and management.
- **15:44.09** `q3a` — Here is our final knowledge check. What are the three key dimensions of the gap analysis in this presentation?
- **15:56.63** `q3b` — The answer is A. Data, people, and skills.

## SE · Evaluation of Options — HAZRIN ASHWAD BIN HAWARI (New Model · Gap Analysis · Evaluation)

- **16:04.56** `e1` — Next, E: Evaluation of Options. Before any investment, our three LMU-MoWA 2.0 proposals should be compared, so that the right one is piloted first.
- **16:17.35** `e2` — We compare them on six criteria: expected benefits, feasibility, cost, implementation risk, data requirements, and staff skills. These ratings are our group's qualitative judgement, not actual TNB costs or tested results.
- **16:34.42** `e3` — Risk-based prioritisation could bring a high benefit, but it depends on clean historical data and agreed risk indicators. Its data requirement and implementation risk are high.
- **16:47.62** `e4` — Route optimisation could reduce travel, but it needs accurate road and crew data, may need a specialised tool, and works best once risk scores exist. Its cost and complexity are likely the highest.
- **17:01.67** `e5` — Automated validation builds directly on the existing digital checklist and QAQC rules. It needs little new data or skill, so its expected cost and risk are the lowest.
- **17:14.64** `e6` — We therefore recommend piloting automated data validation and alerts first. It is the most feasible option, and it improves the data quality that the other two options depend on. Risk-based prioritisation could follow, and route optimisation last.
- **17:32.52** `e7` — The pilot could be judged with four indicators: the share of records passing validation at first submission, the number of records returned by QAQC, the time from site visit to approved report, and user satisfaction. Targets would be set after a baseline is measured.

## S8 · Benefits & Challenges — HAZRIN ASHWAD BIN HAWARI (New Model · Gap Analysis · Evaluation)

- **17:52.69** `bc1` — Let's bring the benefits and challenges together.
- **17:56.08** `bc2` — The benefits are operational efficiency, better data quality, improved productivity, and better decision-making.
- **18:04.59** `bc3` — But digital transformation also brings challenges. Implementation costs must be justified. Internet connectivity is limited at some remote sites. Cybersecurity is critical, because land and asset locations are sensitive information. Employees need ongoing training. And system integration between platforms must be carefully managed.
- **18:28.75** `bc4` — These challenges are manageable, but only if they are planned for from the beginning.

## S9 · Conclusion — HAZRIN ASHWAD BIN HAWARI (New Model · Gap Analysis · Evaluation)

- **18:36.08** `cc1` — To conclude. Land is one of TNB's most valuable assets, and land data is what protects it.
- **18:43.68** `cc2` — Using the HINGE approach, we scanned the horizon, audited the current workflow, generated a new model, analysed the gaps in data, people, and skills, and evaluated the options to choose a pilot.
- **18:57.67** `cc3` — LMU-MoWA shows that digital transformation is already delivering results. The next step is to make that data more connected, more validated, and more useful for decisions.
- **19:11.02** `cc3b` — Our proposed LMU-MoWA 2.0 adds three enhancements: risk-based inspection prioritisation, automated multi-site route optimisation, and automated data validation with exception alerts, supported by continuous investment in people and digital skills.
- **19:31.32** `cc4` — Better data. Smarter decisions. More efficient land management. Thank you for watching.
