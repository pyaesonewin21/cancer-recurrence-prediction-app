# RecurCheck

RecurCheck is an educational Streamlit prototype that estimates thyroid cancer recurrence risk to support post-treatment follow-up. It uses 14 patient inputs, which are processed into the 22 features expected by the final tuned Logistic Regression model.

## Project Files

- `home.py` — landing page
- `pages/1_Predict_Recurrence.py` — patient input, prediction and personalised explanation
- `assets/recurcheckicon.png` — RecurCheck logo
- `thyroid_recurrence_model.pkl` — final tuned Logistic Regression model
- `age_scaler.pkl` — saved StandardScaler used to process Age
- `model_columns.pkl` — final 22 model feature names in the required order
- `feature_means.pkl` — training-feature means used for the patient-specific explanation
- `.streamlit/config.toml` — Streamlit theme settings
- `requirements.txt` — required Python packages

## Run the Application

Open a terminal in the main project folder and run:

```bash
pip install -r requirements.txt
streamlit run home.py