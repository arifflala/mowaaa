# Narration script (timed)

Times are positions in the 20:00 edit. Voices are synthetic guide tracks; each presenter can re-record their beats (same file names in `assets/voice/`) and re-run `tools/build.py`.


## S1 · Introduction — Presenter 1 (Introduction & Horizon Scanning)

- **00:00.50** `h1` — Four point nine hours. That is how long one land health assessment used to take at TNB, from the desk, to the field, to the final report.
- **00:10.06** `h2` — Today, the same assessment takes less than one hour.
- **00:13.16** `h3` — So what changed? And what should change next?
- **00:24.96** `i1` — Welcome to our video presentation for BTM532, Management of Digital Transformation. Our topic is Digital Transformation in Land Data Collection, a case study of TNB Land Management, under LMU-PSD.
- **00:42.54** `i2` — Tenaga Nasional Berhad manages a very large portfolio of land and buildings across Malaysia. This land carries power stations, substations, and transmission lines, the infrastructure that keeps the country's electricity flowing.
- **00:58.99** `i3` — To protect these assets, TNB carries out a Land Health Assessment, or LHA. It is an on-ground inspection that confirms whether anyone is illegally occupying, using, or developing land that belongs to TNB, or land reserved for its infrastructure.
- **01:17.48** `i4` — Good decisions about land depend on good land data. If the data is late, incomplete, or inaccurate, encroachment can go unnoticed, and enforcement becomes harder.
- **01:29.59** `i5` — In this video, we study how LMU-PSD moved land data collection from paper to a digital, GIS-based workflow, using two systems: MoWA, the Mobile and Web Application, and SmartView.
- **01:44.18** `i6` — We use the HINGE approach: Horizon Scanning, Internal Audit, New Model Generation, and Gap Analysis. Four presenters, four stages. Let's begin.

## S2 · Horizon Scanning — Presenter 1 (Introduction & Horizon Scanning)

- **01:58.33** `hs1` — Horizon Scanning looks outward. It asks which external forces are pushing an organisation to change the way it works.
- **02:05.88** `hs2` — The first force is the demand for accurate land information. Land disputes, development pressure, and regulatory compliance all require evidence that is precise, current, and easy to verify.
- **02:18.81** `hs3` — The second force is geospatial technology. Geographic Information Systems, or GIS, allow every land parcel to be stored as a digital boundary, layered with cadastral maps, satellite images, and asset records, all in one place.
- **02:34.62** `hs4` — The third force is mobile technology. Today, a field officer can carry the map, the checklist, and the camera in a single tablet, and satellite positioning ties every observation to an exact location.
- **02:48.24** `hs5` — The fourth force is digital documentation. Paper files can be lost, damaged, or hard to share. Digital records are time-stamped, searchable, and can be reviewed by many people at once.
- **03:00.95** `hs6` — The fifth force is data integration. When field data flows directly into a central database, the organisation works from a single source of truth, instead of many separate spreadsheets.
- **03:12.79** `hs7` — Together, these forces point to one goal: operational efficiency. Doing the same work faster, with fewer errors, and with less waste.
- **03:23.13** `hs8` — Now, compare this with how LHA was carried out before. Under the previous method, sites were listed from a master list, and work packages were assigned using Excel.
- **03:33.96** `hs9` — Officers printed land grants and GIS maps, keyed coordinates manually into navigation apps, and filled in checklists. Later, maps, titles, checklists, and photos were compiled by hand into a report in Word or PDF.
- **03:50.76** `hs10` — According to LMU-PSD's own project briefing, this created five implications: a time-consuming process, low productivity, waste in paper, printing, and man-hours, weak data integrity and process monitoring, and lower job satisfaction.
- **04:08.91** `hs11` — This is why land data collection is a strong candidate for digital transformation. The technology is mature, and the pain points are real.
- **04:19.37** `q1a` — Let's pause for a quick knowledge check. What is the biggest challenge in traditional land data collection? Take a moment to think.
- **04:34.08** `q1b` — The answer is B. Slow, manual, paper-based work that weakens data integrity.

## S3 · Internal Audit · Current Workflow — Presenter 2 (Internal Audit)

- **04:45.20** `ia1` — Thank you. I will now present the Internal Audit, which looks inside the organisation. What is the workflow today, who does what, and which tools are used?
- **04:56.94** `ia2` — LHA at LMU-PSD can be described in six stages: planning and preparation, site inspection, data collection, data verification, reporting, and data management.
- **05:10.76** `ia3` — Stage one, planning and preparation. In a desktop study, the team works from a controlled master list for LHA nationwide, checks locations and documents against TNB GIS, and assigns work packages to field crews.
- **05:29.00** `ia4` — The team also checks GIS layers, cadastral maps, and satellite or drone imagery, then prepares a cost-effective route plan to reach each parcel.
- **05:41.04** `ia5` — Stage two, site inspection. Field crews navigate to TNB land, and physically inspect each parcel against a checklist.
- **05:51.27** `ia6` — Stage three, data collection. Officers record locations and capture photos, drone images, or videos of any suspected encroachment. If necessary, they also interview nearby occupants or communities.
- **06:07.83** `ia7` — Stage four, data verification. A quality control process checks that every LHA outcome follows TNB's standard, and identifies gaps for improvement.
- **06:20.58** `ia8` — Stage five, reporting. Findings, including maps, photos, and checklists, are finalised into a report based on a pre-defined template.
- **06:31.85** `ia9` — And stage six, data management. Results are visualised in a dashboard for summary reporting, live updates, and monitoring.
- **06:42.33** `ia10` — In terms of roles, the workflow involves office users who assign and review work, field crews who collect data on site, and reviewers who carry out quality assurance.
- **06:55.35** `ia11` — The audit shows a clear strength. Since MoWA was introduced, most of these stages are already digital. But it also tells us where to look next: how well the systems connect, how data is checked, and how ready people are to use them.

## S4 · Internal Audit · Existing Digital Systems — Presenter 2 (Internal Audit)

- **07:15.05** `es1` — Let's look at the two digital systems selected for this case study.
- **07:20.41** `es2` — The first is LMU-MoWA, the Mobile and Web Application. It was developed with Esri technology, and runs on ArcGIS Server, connected to TNB's existing spatial database.
- **07:36.38** `es3` — The web application is used in the office. Its dashboard gives a visual summary of LHA progress and performance.
- **07:44.87** `es4` — Users can select, query, assign, and review work packages, and allocate new packages to field crews.
- **07:52.86** `es5` — It also manages user accounts and access, and generates reports automatically, using standard templates.
- **08:01.87** `es6` — The mobile application is used in the field. It shows TNB land as a GIS map, with each assigned parcel clearly outlined.
- **08:11.82** `es7` — A navigation feature helps the field crew reach the site, and a digital checklist replaces the paper form during the assessment. An audit trail also records each user's log-in history.
- **08:25.96** `es8` — According to the project briefing, the mobile forms can also work offline, and synchronise when the connection returns. That matters for rural substations and transmission corridors.
- **08:39.47** `es9` — The second system is SmartView. In the LMU-MoWA architecture, SmartView, also called Lite Editor, sits on the Smallworld side of TNB's GIS core. LHA report details from MoWA are passed downstream and updated in the GIS core, where they can be viewed and referenced from the office.
- **09:03.52** `es10` — We do not have verified screenshots of SmartView, so it is shown here only as a labelled conceptual illustration, and we make no claims beyond its role in this architecture.
- **09:17.18** `es11` — So what has MoWA achieved? LMU-PSD's briefing reports an overall eighty-three percent reduction in end-to-end process time, from about four point nine hours to zero point eight four hours per assessment.
- **09:34.18** `es12` — It also reports a zero printing policy that saved more than two hundred and twelve thousand pages across 2024 and 2025, and an increase from around two thousand five hundred to seven thousand parcels assessed per year. These are the organisation's own figures, presented as reported.
- **09:56.97** `q2a` — Time for knowledge check number two. Which digital systems are selected in this TNB case study?
- **10:10.67** `q2b` — The answer is C. MoWA, the Mobile and Web Application, and SmartView.

## S5 · New Model Generation — Presenter 3 (New Model Generation)

- **10:21.55** `nm1` — Thank you. I will now present New Model Generation, where we propose how the current model could be improved. Everything in this section is a proposal by our group. It does not describe features that already exist.
- **10:34.91** `nm2` — Our starting point is simple. MoWA has already digitised the workflow. The next step is to make the data smarter, more connected, and easier to trust.
- **10:45.81** `nm3` — Proposal one: standardised digital inspection forms. One controlled form library, with clear definitions for every field, so that every region records encroachment in the same way.
- **10:58.46** `nm4` — Proposal two: improved data integration. In the current architecture, the Esri environment uses existing shapefile data from the Smallworld GIS core, and sends reports back downstream. We propose a more automated, scheduled integration, so both sides stay aligned with less manual handling.
- **11:17.90** `nm5` — Proposal three: stronger GPS coordinate recording. Each observation would store its accuracy reading, and the form would warn the officer when the signal is too weak.
- **11:28.83** `nm6` — Proposal four: smarter photo attachment. Each photo would be linked to the parcel and the checklist item it proves, with its location and time preserved.
- **11:39.26** `nm7` — Proposal five: automated data validation. Before a record is submitted, rules would check for missing fields, missing photos, or a location outside the parcel boundary. Simple errors are caught in the field, not weeks later in review.
- **11:54.89** `nm8` — And proposal six: centralised data management, with one governed data environment, clear data ownership, and a single version of every parcel record.
- **12:05.45** `nm9` — We chose these six proposals because each one responds to a question raised in the internal audit: how well the systems connect, how data is checked, and how ready people are to use them.

## S6 · New Model · Proposed Future Workflow — Presenter 3 (New Model Generation)

- **12:19.36** `fw1` — Let's see how these proposals fit together in a future workflow.
- **12:22.93** `fw2` — It starts with the field officer, who receives a work package that is already linked to the right parcel, map, and form.
- **12:29.42** `fw3` — Next comes mobile data collection. The officer completes the standardised form on a tablet, online or offline.
- **12:36.31** `fw4` — Then GPS and GIS information is added automatically: coordinates with their accuracy, the parcel boundary, and geo-tagged photos.
- **12:45.23** `fw5` — The record is synchronised into a centralised data environment, where field data and GIS data meet in one place.
- **12:52.67** `fw6` — Automated data validation runs immediately. Incomplete or inconsistent records are flagged, and returned to the officer with a clear reason.
- **13:01.44** `fw7` — Records that pass move to verification, where a reviewer focuses on judgement, such as whether an encroachment is real, rather than on checking empty fields.
- **13:11.02** `fw8` — Verified results feed automated reporting, using standard templates, so reports no longer need to be compiled by hand.
- **13:18.72** `fw9` — Finally, everything flows into a management dashboard, where managers can see progress, hotspots, and exceptions across the country.
- **13:27.40** `fw10` — What benefits do we expect? We present these as targets, not results.
- **13:31.86** `fw11` — First, improved efficiency, because fewer records bounce back from review. Second, better data accuracy, because errors are prevented at the point of capture.
- **13:41.38** `fw12` — Third, reduced repetitive work, because data is entered once, and reused across forms, reports, and the GIS core.
- **13:48.75** `fw13` — Fourth, improved monitoring, because managers can see exceptions as they happen. And fifth, better management decisions, because decisions are based on complete, consistent, and verified data.
- **14:01.37** `fw14` — To measure success, we suggest three key performance indicators: the percentage of records that pass validation the first time, the average time from site visit to approved report, and the number of manual corrections per hundred records.
- **14:15.71** `fw15` — Each target should be set only after LMU measures a baseline from current MoWA records, so that any improvement is proven, not assumed.
- **14:25.56** `fw16` — We also recommend a phased rollout: a pilot in one region, a review of the results together with field crews, and only then a wider deployment.

## S7 · Gap Analysis — Presenter 4 (Gap Analysis & Conclusion)

- **14:38.60** `ga1` — Thank you. I will now present the Gap Analysis. A gap analysis compares where we are today, the current state, with where we want to be, the future state.
- **14:49.90** `ga2` — We focus on three dimensions: data, people, and skills.
- **14:55.47** `ga3` — First, it is fair to recognise the current state. LMU-PSD already has digital workflows, from work assignment to dashboarding. Data management is GIS-based, and reporting is partly automated with standard templates.
- **15:12.25** `ga4` — Let's start with data. Today, quality is protected mainly by review after submission, and data moves between two GIS environments. In the future state, we want better data integration, standardised digital information, and automated validation at the point of capture.
- **15:31.30** `ga5` — The gap is about trust in the data. To close it, LMU needs agreed data standards, validation rules, and clear ownership for each parcel record.
- **15:42.90** `ga6` — Next, people. Today, field crews, office users, and quality reviewers each play their part in the workflow. In the future, their roles shift. Reviewers spend more time on judgement, and managers act on the exceptions shown in the dashboard.
- **15:59.12** `ga7` — The gap here is change management. Standard operating procedures must be updated, and each role must understand why the new model helps them, not only which buttons to press.
- **16:12.62** `ga8` — Finally, skills. Today, staff are trained to use MoWA for their own tasks. The future state needs continuous digital upskilling: GIS literacy, data quality awareness, basic dashboard analysis, and cybersecurity hygiene.
- **16:29.30** `ga9` — The gap is that digital skills cannot be a one-time course. We recommend a structured learning path, digital champions in each team, and short refresher sessions whenever the system changes.
- **16:43.46** `ga10` — To summarise: the technology foundation is strong. The remaining gap is about connected data, prepared people, and continuously growing skills.
- **16:54.73** `ga11` — So, does LMU-MoWA facilitate work effectiveness? Based on the organisation's reported results, yes. And those who benefit include field crews, supervisors, quality reviewers, and management.
- **17:10.36** `q3a` — Here is our final knowledge check. What are the three key dimensions of the gap analysis in this presentation?
- **17:24.95** `q3b` — The answer is A. Data, people, and skills.

## S8 · Benefits & Challenges — Presenter 4 (Gap Analysis & Conclusion)

- **17:32.27** `bc1` — Let's bring the benefits and challenges together.
- **17:35.71** `bc2` — The benefits are operational efficiency, better data quality, improved productivity, and better decision-making.
- **17:44.88** `bc3` — But digital transformation also brings challenges. Implementation costs must be justified. Internet connectivity is limited at some remote sites. Cybersecurity is critical, because land and asset locations are sensitive information. Employees need ongoing training. And system integration between platforms must be carefully managed.
- **18:09.69** `bc3b` — For each challenge, we propose a response: a phased budget tied to the pilot, offline-first forms for weak coverage, role-based access and encryption for sensitive data, a structured training plan, and an integration roadmap agreed with the GIS core team.
- **18:28.95** `bc4` — These challenges are manageable, but only if they are planned for from the beginning.

## S9 · Conclusion — Presenter 4 (Gap Analysis & Conclusion)

- **18:36.69** `cc1` — To conclude. Land is one of TNB's most valuable assets, and land data is what protects it.
- **18:44.93** `cc2` — Using the HINGE approach, we scanned the horizon, audited the current workflow, generated a new model, and analysed the gaps in data, people, and skills.
- **18:56.76** `cc3` — LMU-MoWA shows that digital transformation is already delivering results. The next step is to make that data more connected, more validated, and more useful for decisions.
- **19:10.75** `cc3b` — Our three key recommendations are: automate validation at the point of capture, strengthen integration between the Esri environment and the GIS core, and invest continuously in people and digital skills.
- **19:26.30** `cc4` — Better data. Smarter decisions. More efficient land management. Thank you for watching.
