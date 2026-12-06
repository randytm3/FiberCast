# FiberCast
Free deployment: create a private GitHub repository, upload app.py, model.py, requirements.txt and optional official logo files mefc.png and university.png. Go to https://share.streamlit.io/ and connect GitHub, select repository and app.py, then deploy. Upload the Excel workbook inside the app. Do not commit confidential workbook or holdout_results.csv to a public repository. Check app access settings before uploading confidential data. Free hosting has resource limits and may sleep.
Local: pip install -r requirements.txt; streamlit run app.py
Model: chronological 24/6/6 split, validation model selection, final refit. Fixed 40 km buffer. Historical lookup is not independent validation. No inventory deduction. Logos are text placeholders until official files supplied.
