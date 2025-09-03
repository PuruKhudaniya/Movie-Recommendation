# Movie-Recommendation — Advanced (Repository)

Includes item-item collaborative similarity and content-based genre similarity.
Files:
- data/movies.csv, data/ratings.csv
- train.py (compute similarity matrices and save artifacts to src/)
- src/ (contains saved matrices after running train.py)
- app.py (Streamlit demo)
- requirements.txt

How to use:
1. pip install -r requirements.txt
2. python train.py
3. streamlit run app.py
