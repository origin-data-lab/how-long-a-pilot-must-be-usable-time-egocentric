<!-- ODL_QUALITY_V2 -->

# Origin Data Lab · Technical Field Note #33

**ODL Usable Time Pilot Length**

[![GitHub](https://img.shields.io/badge/GitHub-Open-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/origin-data-lab/how-long-a-pilot-must-be-usable-time-egocentric) [![Hugging Face](https://img.shields.io/badge/Hugging_Face-Open-FFD21E?style=for-the-badge&logo=huggingface&logoColor=white)](https://huggingface.co/datasets/origin-data-lab/how-long-a-pilot-must-be-usable-time-egocentric) [![Kaggle](https://img.shields.io/badge/Kaggle-Open-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white)](https://www.kaggle.com/datasets/origindatalab/odl-usable-time-pilot-length) [![Technical Note](https://img.shields.io/badge/Technical_Note-Open-0B1220?style=for-the-badge&logo=read-the-docs&logoColor=white)](https://origindatalab.io/technical-field-notes/how-long-a-pilot-must-be-usable-time-egocentric.html)

[English technical note](https://origindatalab.io/technical-field-notes/how-long-a-pilot-must-be-usable-time-egocentric.html) | [Korean technical note](https://origindatalab.io/ko/technical-field-notes/how-long-a-pilot-must-be-usable-time-egocentric.html)

---

# ODL Field Note #33 — Usable-time pilot length vs accuracy
```bash
pip install pandas numpy matplotlib
# put qc_per_second_15days.csv (Field Note #30) and qc_per_second_days22-25.csv (Field Note #32) in ./data
python3 analysis/fn33_analyze.py
```
Included: the range each pilot length would report per condition, the ranking accuracy between conditions, and usable time per recording session. Images and raw recordings are not distributed.
Licence: Creative Commons Attribution 4.0 International (CC BY 4.0) for derived data and figures; MIT for code.

<!-- ODL_ENTITY_V1 -->
## About Origin Data Lab

**Origin Data Lab** (origindatalab.io, OriginDataLab Co., Ltd.) is a real-world data collection company based in **Yangyang, Gangwon State, South Korea**. We plan and run egocentric, stereo+IMU and field video capture for physical AI and robotics teams, with documented QA such as the measurements in this dataset. Not affiliated with "Origin Lab" (game data) or "OriginLab" (Origin/OriginPro software).

- **[Request sample data](https://origindatalab.io/contact.html?topic=sample&note=fn33&utm_source=github&utm_medium=referral&utm_campaign=field-notes)**: stereo+IMU or phone+IMU egocentric capture
- **[Custom data collection](https://origindatalab.io/data-services.html?utm_source=github&utm_medium=referral)**: field capture in South Korea and Bangladesh
- **[All technical field notes](https://origindatalab.io/technical-field-notes/?utm_source=github&utm_medium=referral)**

## Visual evidence

Figures are taken from the released technical-note package. Interpret with the original methods and limitations.

### Figure 1

![Line chart of the share of bare-hand pilots within 3, 5 and 10 points by pilot length; within 5 points rises 34, 49, 69, 88, 98, 100 percent](figures/fn33_pilot_accuracy.png)

*How often a bare-hand pilot lands close to the 18.5-hour value.*

### Figure 2

![Range chart of what pilots report by length for three conditions; bare hands narrows from 23–67 percent at 10 minutes to 50–53 percent at 8 hours around 51.3 percent](figures/fn33_pilot_range_by_length.png)

*What a pilot of each length would have reported (middle 90% of start times).*

### Figure 3

![Scatter of usable percent per recording session against session length on a log scale; short sessions spread from 0 to 100 percent, long sessions cluster by condition](figures/fn33_sessions_funnel.png)

*Usable time per recording session.*


---

## Explore Origin Data Lab

[![GitHub](https://img.shields.io/badge/GitHub-Open-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/origin-data-lab/how-long-a-pilot-must-be-usable-time-egocentric) [![Hugging Face](https://img.shields.io/badge/Hugging_Face-Open-FFD21E?style=for-the-badge&logo=huggingface&logoColor=white)](https://huggingface.co/datasets/origin-data-lab/how-long-a-pilot-must-be-usable-time-egocentric) [![Kaggle](https://img.shields.io/badge/Kaggle-Open-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white)](https://www.kaggle.com/datasets/origindatalab/odl-usable-time-pilot-length) [![Technical Note](https://img.shields.io/badge/Technical_Note-Open-0B1220?style=for-the-badge&logo=read-the-docs&logoColor=white)](https://origindatalab.io/technical-field-notes/how-long-a-pilot-must-be-usable-time-egocentric.html)

[Official Website](https://origindatalab.io/) | [Technical Field Notes](https://origindatalab.io/technical-field-notes/) | [English Note](https://origindatalab.io/technical-field-notes/how-long-a-pilot-must-be-usable-time-egocentric.html) | [Korean Note](https://origindatalab.io/ko/technical-field-notes/how-long-a-pilot-must-be-usable-time-egocentric.html)

[GitHub](https://github.com/origin-data-lab/how-long-a-pilot-must-be-usable-time-egocentric) | [Hugging Face](https://huggingface.co/datasets/origin-data-lab/how-long-a-pilot-must-be-usable-time-egocentric) | [Kaggle Dataset](https://www.kaggle.com/datasets/origindatalab/odl-usable-time-pilot-length) | [Kaggle Notebook](https://www.kaggle.com/code/origindatalab/odl-usable-time-pilot-length-notebook)
