# Presentation Datasets - Quick Reference

## Quick Copy-Paste Examples

### Hate Speech Detection Examples

**Example 1 (Hate Speech):**
```
I hate those people they are so stupid and should just disappear
```

**Example 2 (Hate Speech):**
```
Why do these idiots even exist? The world would be better without them
```

**Example 3 (Normal):**
```
The weather is really nice today
```

**Example 4 (Normal):**
```
I love reading books and learning new things
```

---

### Fake News Detection Examples

**Example 1 (Fake News):**
```
BREAKING: Scientists discover aliens living among us! You won't believe what happens next!
```

**Example 2 (Fake News):**
```
SHOCKING: Government hiding truth about secret technology that will change everything
```

**Example 3 (True News):**
```
Local school announces new scholarship program for students
```

**Example 4 (True News):**
```
The weather forecast predicts rain for tomorrow
```

---

## Dataset Files Location

All sample datasets are saved in:
```
data/samples/
```

### Files:
1. **hate_speech_samples.csv** - 20 hate speech examples
2. **fake_news_samples.csv** - 20 fake news examples  
3. **combined_demo_dataset.csv** - 30 combined examples

---

## For Your Presentation

### Step 1: Show the Dataset Files
- Open `data/samples/combined_demo_dataset.csv` in Excel
- Show the structure: text, labels, sources
- Explain the multi-label format

### Step 2: Live Demo
- Use examples from the CSV files
- Copy-paste into the website
- Show real-time predictions
- Explain confidence scores

### Step 3: Show Different Categories
- Test hate speech examples
- Test fake news examples
- Test normal examples
- Compare predictions

---

## Dataset Statistics for Slides

**Hate Speech Dataset:**
- Total: 20 samples
- Hate: 10 (50%)
- Normal: 10 (50%)

**Fake News Dataset:**
- Total: 20 samples
- Fake: 10 (50%)
- True: 10 (50%)

**Combined Dataset:**
- Total: 30 samples
- Hate Speech: 10 (33%)
- Fake News: 10 (33%)
- Normal: 10 (33%)

---

## Quick Test Script

You can test all samples at once by creating a test script:

```python
import pandas as pd

# Load combined dataset
df = pd.read_csv('data/samples/combined_demo_dataset.csv')

# Test each sample
for idx, row in df.iterrows():
    print(f"\nSample {idx+1}: {row['category']}")
    print(f"Text: {row['text']}")
    print(f"Expected - Hate: {row['hate_label']}, Fake: {row['fake_label']}")
    # Call your prediction API here
```

---

## Notes

- All datasets are in CSV format (Excel-compatible)
- Files are ready to use - no download needed
- Samples are balanced for fair demonstration
- Can be expanded with more examples if needed

