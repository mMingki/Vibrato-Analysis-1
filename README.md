vibrato analysis



1. Objective

: To compare eGeMAPS features between non-vibrato and vibrato vocal recordings, and analyze the impact of vibrato on vocal characteristics.



2\. Data

\- `audio\_preprocessed/vocal\_no\_vibrato\_mono.wav`: Converted non-vibrato vocal recording (mono)  

\- `audio\_preprocessed/vocal\_vibrato\_mono.wav`: Converted vibrato vocal recording (mono)

\- `features/novibrato\_eGeMAPSv01b.csv`: Non-vibrato vocal features  

\- `features/vibrato\_eGeMAPSv01b.csv`: Vibrato vocal features





3\. Results

\- Feature differences are largest in the order

: F0\_range > loudness\_mean > spectral\_flux  

\- `features/feature\_diff\_summary.csv`: CSV of comparison results  

\- `result/feature\_difference.png`: Graph of comparison results



4\. Experimental Insights

\- Vibrato strongly increases pitch range (F0\_range), indicating wider frequency modulation  

\- Loudness\_mean and spectral\_flux also increase, suggesting more dynamic and textured sound  

\- Other features show smaller differences, implying vibrato mostly affects pitch and energy distribution



5\. Limitations

\- Analysis is based on a small dataset (pilot study)  

\- Only a subset of eGeMAPS features was considered  

\- Temporal dynamics and perceptual evaluations were not incorporated

\- During recording, pitch tended to be slightly higher in vibrato segments, and small variations in note length and dynamics across phrases were observed, suggesting that recording conditions and individual vocal performance affected the data; these factors could be better controlled in future recordings.





